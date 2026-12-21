package engine

import (
	"errors"
	"fmt"
	"net/url"
	"regexp"
	"sort"
	"strings"

	"github.com/software-construction/orchestrator-runtime/internal/model"
)

var safeOperations = map[string]bool{"read": true, "coordination_write": true, "create": true, "modify": true, "execute_test": true}
var semverPattern = regexp.MustCompile(`^(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)$`)
var planIDPattern = regexp.MustCompile(`^OP-[A-Z0-9-]+$`)

func ValidateRequest(req model.CreateRunRequest, registry map[string]model.SkillConfig, allowInsecureLocal bool) error {
	p := req.Plan
	if p.ContractID != "software-construction.OrchestrationPlan" || p.ContractVersion != "1.0.0" {
		return errors.New("unsupported OrchestrationPlan contract")
	}
	if !planIDPattern.MatchString(p.PlanID) || !semverPattern.MatchString(p.PlanVersion) || p.ProjectContextRef == "" || strings.TrimSpace(p.RequestedOutcome) == "" {
		return errors.New("plan_id, SemVer plan_version, project_context_ref and requested_outcome are required")
	}
	if p.Scope.InScope == nil || p.Scope.OutOfScope == nil || p.Scope.AllowedOperations == nil || p.SelectedSkills == nil || p.WorkPackages == nil || p.DependencyEdges == nil || p.AcceptancePolicy == nil {
		return errors.New("all required contract arrays must be present, using [] when empty")
	}
	if len(p.SelectedSkills) == 0 {
		return errors.New("selected_skills must not be empty")
	}
	if p.ExecutionMode != "execute" && p.ExecutionMode != "plan_only" {
		return errors.New("execution_mode must be execute or plan_only")
	}
	if p.ProjectMode != "greenfield" && p.ProjectMode != "brownfield" && p.ProjectMode != "unknown" {
		return errors.New("invalid project_mode")
	}
	if p.Status != "validated" && p.Status != "approved" {
		return errors.New("plan status must be validated or approved")
	}
	if p.ExecutionMode == "execute" && p.Status != "approved" {
		return errors.New("execution requires plan.status=approved")
	}
	if p.ExecutionMode == "execute" && len(p.ApprovalRefs) == 0 {
		return errors.New("execution requires at least one approval_ref; v0.1 trusts the authenticated planner and does not verify the approval itself")
	}
	if len(p.WorkPackages) == 0 || len(req.WorkPackages) == 0 {
		return errors.New("at least one WorkPackage is required")
	}
	if len(p.Scope.AllowedOperations) == 0 {
		return errors.New("scope.allowed_operations must be explicit")
	}
	for _, op := range p.Scope.AllowedOperations {
		if !safeOperations[op] {
			return fmt.Errorf("operation %q is unsupported by runtime v0.1; external, deploy and delete actions are denied", op)
		}
	}

	nodeSet := map[string]bool{}
	for _, id := range p.WorkPackages {
		if strings.TrimSpace(id) == "" {
			return errors.New("empty WorkPackage id")
		}
		if nodeSet[id] {
			return fmt.Errorf("duplicate WorkPackage id: %s", id)
		}
		nodeSet[id] = true
	}
	wpMap := map[string]model.WorkPackage{}
	for _, wp := range req.WorkPackages {
		if wp.Required == nil {
			return fmt.Errorf("WorkPackage %s must explicitly declare required=true or false", wp.ID)
		}
		if !nodeSet[wp.ID] {
			return fmt.Errorf("WorkPackage %s is not listed by plan", wp.ID)
		}
		if _, ok := wpMap[wp.ID]; ok {
			return fmt.Errorf("duplicate WorkPackage payload: %s", wp.ID)
		}
		if wp.SkillID == "" || !semverPattern.MatchString(wp.SkillVersion) {
			return fmt.Errorf("WorkPackage %s requires skill id and SemVer version", wp.ID)
		}
		if len(wp.Payload) == 0 {
			wp.Payload = []byte(`{}`)
		}
		if wp.MaxAttempts < 1 {
			wp.MaxAttempts = 1
		}
		if wp.MaxAttempts > 8 {
			return fmt.Errorf("WorkPackage %s max_attempts exceeds runtime cap 8", wp.ID)
		}
		if wp.TimeoutSeconds <= 0 {
			wp.TimeoutSeconds = 900
		}
		if wp.TimeoutSeconds > 7200 {
			return fmt.Errorf("WorkPackage %s timeout exceeds runtime cap", wp.ID)
		}
		for _, target := range wp.WriteSet {
			for _, protected := range p.Scope.ProtectedResources {
				if resourceOverlap(target, protected) {
					return fmt.Errorf("WorkPackage %s write_set overlaps protected resource %q", wp.ID, protected)
				}
			}
		}
		for _, op := range wp.Operations {
			if !safeOperations[op] {
				return fmt.Errorf("WorkPackage %s requests unsupported operation %q", wp.ID, op)
			}
			if !contains(p.Scope.AllowedOperations, op) {
				return fmt.Errorf("WorkPackage %s operation %q exceeds plan scope", wp.ID, op)
			}
		}
		if len(wp.Operations) == 0 {
			return fmt.Errorf("WorkPackage %s must declare operations", wp.ID)
		}
		wpMap[wp.ID] = wp
	}
	if len(wpMap) != len(nodeSet) {
		return errors.New("every plan WorkPackage must have exactly one execution payload")
	}

	selected := map[string]bool{}
	for _, s := range p.SelectedSkills {
		if s.SkillID == "" || !semverPattern.MatchString(s.SkillVersion) || strings.TrimSpace(s.SelectionRationale) == "" {
			return errors.New("each selected skill requires skill_id, SemVer skill_version and selection_rationale")
		}
		key := s.SkillID + "@" + s.SkillVersion
		if selected[key] {
			return fmt.Errorf("duplicate selected skill: %s", key)
		}
		selected[key] = true
	}
	for id, wp := range wpMap {
		key := wp.SkillID + "@" + wp.SkillVersion
		if !selected[key] {
			return fmt.Errorf("WorkPackage %s uses skill/version not selected by plan: %s", id, key)
		}
		if p.ExecutionMode == "execute" {
			conf, ok := registry[key]
			if !ok {
				return fmt.Errorf("skill not found in trusted registry: %s", key)
			}
			if !conf.Enabled || conf.Status != "approved" || conf.CapabilityStatus != "evaluated_for_profiles" {
				return fmt.Errorf("skill %s is not dispatchable: requires enabled=true, status=approved and capability_status=evaluated_for_profiles", key)
			}
			if conf.Endpoint == "" {
				return fmt.Errorf("skill %s has no configured adapter endpoint", key)
			}
			u, err := url.Parse(conf.Endpoint)
			if err != nil || u.Host == "" {
				return fmt.Errorf("skill %s has invalid adapter endpoint", key)
			}
			if u.Scheme != "https" && !(allowInsecureLocal && u.Scheme == "http" && isLocalHost(u.Hostname())) {
				return fmt.Errorf("skill %s endpoint must use HTTPS (HTTP is allowed only for explicitly enabled localhost development)", key)
			}
		}
	}

	adjacency := map[string][]string{}
	indegree := map[string]int{}
	for id := range nodeSet {
		indegree[id] = 0
	}
	for _, e := range p.DependencyEdges {
		if !nodeSet[e.From] || !nodeSet[e.To] {
			return fmt.Errorf("dependency edge references unknown WorkPackage: %s -> %s", e.From, e.To)
		}
		if e.From == e.To {
			return fmt.Errorf("self dependency: %s", e.From)
		}
		if e.Type != "hard" && e.Type != "soft" && e.Type != "synchronization" {
			return fmt.Errorf("invalid dependency type: %s", e.Type)
		}
		adjacency[e.From] = append(adjacency[e.From], e.To)
		indegree[e.To]++
	}
	queue := make([]string, 0)
	for n, d := range indegree {
		if d == 0 {
			queue = append(queue, n)
		}
	}
	sort.Strings(queue)
	seen := 0
	for len(queue) > 0 {
		n := queue[0]
		queue = queue[1:]
		seen++
		for _, to := range adjacency[n] {
			indegree[to]--
			if indegree[to] == 0 {
				queue = append(queue, to)
				sort.Strings(queue)
			}
		}
	}
	if seen != len(nodeSet) {
		return errors.New("dependency graph contains a cycle")
	}
	return nil
}
func contains(xs []string, target string) bool {
	for _, x := range xs {
		if x == target {
			return true
		}
	}
	return false
}
func isLocalHost(host string) bool {
	return host == "localhost" || host == "127.0.0.1" || host == "::1"
}

func resourceOverlap(a, b string) bool {
	a = strings.TrimSuffix(strings.TrimSpace(a), "/")
	b = strings.TrimSuffix(strings.TrimSpace(b), "/")
	if a == "" || b == "" {
		return false
	}
	return a == b || strings.HasPrefix(a, b+"/") || strings.HasPrefix(b, a+"/")
}
