package engine

import (
	"bytes"
	"context"
	"crypto/sha256"
	"encoding/hex"
	"encoding/json"
	"errors"
	"fmt"
	"io"
	"net/http"
	"os"
	"sort"
	"strings"
	"sync"
	"time"

	"github.com/software-construction/orchestrator-runtime/internal/model"
	"github.com/software-construction/orchestrator-runtime/internal/registry"
	"github.com/software-construction/orchestrator-runtime/internal/scheduler"
	"github.com/software-construction/orchestrator-runtime/internal/store"
)

type Engine struct {
	mu                 sync.Mutex
	faultMu            sync.RWMutex
	fault              error
	log                *store.EventLog
	registry           map[string]model.SkillConfig
	roleBySkill        map[string]registry.RoleRegistryEntry
	workers            int
	poll               time.Duration
	allowInsecureLocal bool
	httpClient         *http.Client
}

func New(log *store.EventLog, skillRegistry map[string]model.SkillConfig, workers int, poll time.Duration, allowInsecureLocal bool) *Engine {
	return NewWithRoleRegistry(log, skillRegistry, registry.RoleRegistry{}, workers, poll, allowInsecureLocal)
}

func NewWithRoleRegistry(log *store.EventLog, skillRegistry map[string]model.SkillConfig, roles registry.RoleRegistry, workers int, poll time.Duration, allowInsecureLocal bool) *Engine {
	roleBySkill := make(map[string]registry.RoleRegistryEntry)
	for _, role := range roles.Entries {
		for _, skill := range role.Skills {
			roleBySkill[skill.SkillID] = role
		}
	}
	return &Engine{log: log, registry: skillRegistry, roleBySkill: roleBySkill, workers: workers, poll: poll, allowInsecureLocal: allowInsecureLocal, httpClient: &http.Client{CheckRedirect: func(req *http.Request, via []*http.Request) error { return http.ErrUseLastResponse }}}
}

// Health returns a durable-storage fault, if any. The engine fails closed after a journal error.
func (e *Engine) Health() error {
	e.faultMu.RLock()
	defer e.faultMu.RUnlock()
	return e.fault
}

func (e *Engine) appendEvent(ev model.Event, snapshot *model.Run) error {
	if err := e.log.Append(ev, snapshot); err != nil {
		e.faultMu.Lock()
		if e.fault == nil {
			e.fault = fmt.Errorf("durable event journal failure: %w", err)
		}
		e.faultMu.Unlock()
		return err
	}
	return nil
}

func (e *Engine) CreateRun(req model.CreateRunRequest) (*model.Run, error) {
	if err := ValidateRequest(req, e.registry, e.allowInsecureLocal); err != nil {
		return nil, err
	}
	if req.Plan.ExecutionMode == "execute" {
		for _, workPackage := range req.WorkPackages {
			role, roleScoped := e.roleBySkill[workPackage.SkillID]
			if !roleScoped {
				continue
			}
			if !role.Enabled || role.Status != "approved" {
				return nil, fmt.Errorf("role %s is not dispatchable: it must be enabled and approved", role.RoleID)
			}
			if err := scheduler.ValidateWriteSet(workPackage.WriteSet, role.WriteScope); err != nil {
				return nil, fmt.Errorf("WorkPackage %s: %w", workPackage.ID, err)
			}
		}
	}
	if len(req.WorkPackages) > 250 {
		return nil, errors.New("runtime v0.1 accepts at most 250 WorkPackages per run")
	}
	for i := range req.WorkPackages {
		if len(req.WorkPackages[i].Payload) == 0 {
			req.WorkPackages[i].Payload = []byte(`{}`)
		}
		if len(req.WorkPackages[i].Payload) > 1024*1024 {
			return nil, fmt.Errorf("WorkPackage %s payload exceeds 1 MiB", req.WorkPackages[i].ID)
		}
		if req.WorkPackages[i].MaxAttempts < 1 {
			req.WorkPackages[i].MaxAttempts = 1
		}
		if req.WorkPackages[i].TimeoutSeconds <= 0 {
			req.WorkPackages[i].TimeoutSeconds = 900
		}
	}
	now := time.Now().UTC()
	raw, _ := json.Marshal(req.Plan)
	hash := sha256.Sum256(append(raw, []byte(now.Format(time.RFC3339Nano))...))
	runID := "WR-" + strings.ToUpper(hex.EncodeToString(hash[:8]))
	traceID := hex.EncodeToString(hash[8:20])
	run := &model.Run{WorkflowRunID: runID, TraceID: traceID, Plan: req.Plan, Status: "planned", CreatedAt: now, UpdatedAt: now, Steps: map[string]*model.Step{}, Limitations: []string{
		"Runtime v0.1 is single-node and single-process; it does not support distributed workers or leader election.",
		"Skill execution requires a trusted HTTP adapter; SKILL.md files are not executable endpoints.",
		"Delivery is at-least-once after uncertain failures; adapters must enforce the supplied idempotency key.",
		"Soft dependency preparation is conservatively serialized like hard dependencies in v0.1.",
		"Runtime completion is not specialist verification, QG approval, release approval or production signoff.",
	}}
	for _, wp := range req.WorkPackages {
		run.Steps[wp.ID] = &model.Step{WorkPackage: wp, Status: "pending", CreatedAt: now, UpdatedAt: now, TransitionReason: "WorkPackage accepted into validated workflow plan", ImplementationStatus: "not_started", VerificationStatus: "not_assessed", HandoffStatus: "not_required"}
		if wp.HandoffRequired {
			run.Steps[wp.ID].HandoffStatus = "pending"
		}
	}
	if req.Plan.ExecutionMode == "plan_only" {
		run.Status = "planned"
	} else {
		run.Status = "ready"
		e.refreshReadiness(run)
	}
	if err := e.appendEvent(model.Event{Timestamp: now, Type: "workflow_run.created", Actor: "runtime", Reason: "Validated orchestration request", RunID: runID}, run); err != nil {
		return nil, err
	}
	return run, nil
}

func (e *Engine) Start(ctx context.Context) {
	e.recover()
	for i := 0; i < e.workers; i++ {
		go e.worker(ctx, i+1)
	}
	go e.scheduler(ctx)
}

func (e *Engine) recover() {
	e.mu.Lock()
	defer e.mu.Unlock()
	for _, r := range e.log.ListRuns() {
		changed := false
		if r.CancelRequested {
			continue
		}
		for _, s := range r.Steps {
			if s.Status == "running" {
				s.Status = "ready"
				s.TransitionReason = "Requeued after process restart; execution outcome may be unknown"
				s.LastError = "worker process restarted while execution outcome was unknown"
				s.ErrorClass = "recovery_uncertain_outcome"
				s.UpdatedAt = time.Now().UTC()
				changed = true
			}
		}
		if changed {
			r.Status = "ready"
			r.CompletedAt = nil
			r.UpdatedAt = time.Now().UTC()
			_ = e.appendEvent(model.Event{Timestamp: time.Now().UTC(), Type: "workflow_run.recovered", Actor: "runtime", Reason: "Requeued in-flight steps after process restart; adapter idempotency is required", RunID: r.WorkflowRunID}, r)
		}
	}
}

func (e *Engine) worker(ctx context.Context, workerID int) {
	for {
		select {
		case <-ctx.Done():
			return
		default:
		}
		runID, stepID, req, conf, ok := e.claim(workerID)
		if !ok {
			select {
			case <-ctx.Done():
				return
			case <-time.After(e.poll):
			}
			continue
		}
		result, err := e.safeDispatch(ctx, runID, stepID, req, conf)
		e.finish(runID, stepID, result, err)
	}
}

func (e *Engine) scheduler(ctx context.Context) {
	ticker := time.NewTicker(e.poll)
	defer ticker.Stop()
	for {
		select {
		case <-ctx.Done():
			return
		case <-ticker.C:
			e.tick()
		}
	}
}

func (e *Engine) tick() {
	e.mu.Lock()
	defer e.mu.Unlock()
	if e.Health() != nil {
		return
	}
	for _, r := range e.log.ListRuns() {
		if r.CancelRequested {
			continue
		}
		changed := false
		for _, s := range r.Steps {
			if s.Status == "retry_wait" && s.RetryAt != nil && !time.Now().UTC().Before(*s.RetryAt) {
				s.Status = "pending"
				s.TransitionReason = "Retry delay elapsed; eligible for scheduling"
				s.RetryAt = nil
				s.UpdatedAt = time.Now().UTC()
				changed = true
			}
		}
		if e.refreshReadiness(r) {
			changed = true
		}
		e.updateRunStatus(r)
		if changed {
			r.UpdatedAt = time.Now().UTC()
			_ = e.appendEvent(model.Event{Timestamp: time.Now().UTC(), Type: "workflow_run.scheduler_tick", Actor: "scheduler", Reason: "Recomputed readiness and retry eligibility", RunID: r.WorkflowRunID}, r)
		}
	}
}

func (e *Engine) refreshReadiness(r *model.Run) bool {
	changed := false
	for id, s := range r.Steps {
		if s.Status != "pending" {
			continue
		}
		ready := true
		blocked := false
		for _, edge := range r.Plan.DependencyEdges {
			if edge.To != id {
				continue
			}
			pre := r.Steps[edge.From]
			if pre == nil {
				blocked = true
				break
			}
			if pre.Status == "failed" || pre.Status == "blocked" || pre.Status == "cancelled" || pre.Status == "partial" {
				blocked = true
				break
			}
			if pre.Status != "succeeded" {
				ready = false
			}
			if pre.WorkPackage.HandoffRequired && pre.HandoffStatus != "accepted" {
				ready = false
			}
		}
		if blocked {
			s.Status = "blocked"
			s.TransitionReason = "Blocked because a prerequisite did not reach accepted completion"
			s.CompletedAt = timePtr(time.Now().UTC())
			s.LastError = "a required dependency did not complete successfully"
			s.UpdatedAt = time.Now().UTC()
			changed = true
		} else if ready {
			s.Status = "ready"
			s.TransitionReason = "All prerequisite conditions satisfied"
			s.UpdatedAt = time.Now().UTC()
			changed = true
		}
	}
	if r.Status == "ready" || r.Status == "running" || r.Status == "waiting" {
		if e.allTerminal(r) {
			e.updateRunStatus(r)
		}
	}
	return changed
}

func (e *Engine) claim(workerID int) (string, string, model.AdapterRequest, model.SkillConfig, bool) {
	e.mu.Lock()
	defer e.mu.Unlock()
	if e.Health() != nil {
		return "", "", model.AdapterRequest{}, model.SkillConfig{}, false
	}
	runs := e.log.ListRuns()
	sort.Slice(runs, func(i, j int) bool { return runs[i].CreatedAt.Before(runs[j].CreatedAt) })
	for _, r := range runs {
		if r.CancelRequested || r.Plan.ExecutionMode != "execute" || r.Status == "completed" || r.Status == "cancelled" || r.Status == "failed" {
			continue
		}
		ids := make([]string, 0, len(r.Steps))
		for id := range r.Steps {
			ids = append(ids, id)
		}
		sort.Strings(ids)
		for _, id := range ids {
			s := r.Steps[id]
			if s.Status != "ready" {
				continue
			}
			if e.conflicts(r, s) {
				continue
			}
			key := s.WorkPackage.SkillID + "@" + s.WorkPackage.SkillVersion
			conf, ok := e.registry[key]
			if !ok {
				continue
			}
			now := time.Now().UTC()
			s.Status = "running"
			s.TransitionReason = "Claimed by scheduler; prerequisites satisfied and write-set lock acquired"
			s.Attempts++
			s.UpdatedAt = now
			if s.StartedAt == nil {
				s.StartedAt = &now
			}
			r.Status = "running"
			r.CompletedAt = nil
			if r.StartedAt == nil {
				r.StartedAt = &now
			}
			r.UpdatedAt = now
			req := model.AdapterRequest{WorkflowRunID: r.WorkflowRunID, TraceID: r.TraceID, PlanID: r.Plan.PlanID, WorkPackageID: id, IdempotencyKey: r.WorkflowRunID + ":" + id, ProjectContextRef: r.Plan.ProjectContextRef, SkillID: keyID(s.WorkPackage.SkillID), SkillVersion: s.WorkPackage.SkillVersion, Operations: s.WorkPackage.Operations, WriteSet: s.WorkPackage.WriteSet, Payload: s.WorkPackage.Payload}
			if err := e.appendEvent(model.Event{Timestamp: now, Type: "work_package.dispatched", Actor: fmt.Sprintf("worker-%d", workerID), Reason: "Dependencies satisfied and write-set lock acquired", RunID: r.WorkflowRunID, StepID: id}, r); err != nil {
				s.Status = "ready"
				s.TransitionReason = "Dispatch journal append failed; step returned to ready"
				continue
			}
			return r.WorkflowRunID, id, req, conf, true
		}
	}
	return "", "", model.AdapterRequest{}, model.SkillConfig{}, false
}

func (e *Engine) conflicts(r *model.Run, candidate *model.Step) bool {
	wanted, roleScoped := e.effectiveWriteKeys(r, candidate)
	for _, otherRun := range e.log.ListRuns() {
		for _, s := range otherRun.Steps {
			if s.Status != "running" {
				continue
			}
			otherKeys, otherRoleScoped := e.effectiveWriteKeys(otherRun, s)
			if (roleScoped || otherRoleScoped) && scheduler.ScopesOverlap(wanted, otherKeys) {
				return true
			}
			if !roleScoped && !otherRoleScoped && intersects(wanted, otherKeys) {
				return true
			}
		}
	}
	return false
}

func (e *Engine) effectiveWriteKeys(r *model.Run, s *model.Step) ([]string, bool) {
	if role, ok := e.roleBySkill[s.WorkPackage.SkillID]; ok && len(role.WriteScope) > 0 {
		return role.WriteScope, true
	}
	return writeKeys(r, s), false
}

func writeKeys(r *model.Run, s *model.Step) []string {
	if len(s.WorkPackage.WriteSet) > 0 {
		return s.WorkPackage.WriteSet
	}
	return []string{"project:" + r.Plan.ProjectContextRef}
}
func intersects(a, b []string) bool {
	for _, x := range a {
		for _, y := range b {
			if resourceOverlap(x, y) {
				return true
			}
		}
	}
	return false
}
func keyID(id string) string { return id }

func (e *Engine) safeDispatch(ctx context.Context, runID, stepID string, req model.AdapterRequest, conf model.SkillConfig) (result model.AdapterResult, err error) {
	defer func() {
		if recovered := recover(); recovered != nil {
			err = fmt.Errorf("adapter dispatch panic recovered: %v", recovered)
			result = model.AdapterResult{Status: "failed", Retryable: true, ErrorClass: "adapter_panic"}
		}
	}()
	return e.dispatch(ctx, runID, stepID, req, conf)
}

func (e *Engine) dispatch(ctx context.Context, runID, stepID string, req model.AdapterRequest, conf model.SkillConfig) (model.AdapterResult, error) {
	body, err := json.Marshal(req)
	if err != nil {
		return model.AdapterResult{}, err
	}
	timeout := 900 * time.Second
	if wp, ok := e.findStep(runID, stepID); ok && wp.WorkPackage.TimeoutSeconds > 0 {
		timeout = time.Duration(wp.WorkPackage.TimeoutSeconds) * time.Second
	}
	callCtx, cancel := context.WithTimeout(ctx, timeout)
	defer cancel()
	httpReq, err := http.NewRequestWithContext(callCtx, http.MethodPost, conf.Endpoint, bytes.NewReader(body))
	if err != nil {
		return model.AdapterResult{}, err
	}
	httpReq.Header.Set("Content-Type", "application/json")
	httpReq.Header.Set("Accept", "application/json")
	httpReq.Header.Set("X-Idempotency-Key", req.IdempotencyKey)
	httpReq.Header.Set("X-Workflow-Run-ID", runID)
	httpReq.Header.Set("X-Trace-ID", req.TraceID)
	if conf.AuthTokenEnv != "" {
		token := os.Getenv(conf.AuthTokenEnv)
		if token == "" {
			return model.AdapterResult{Status: "failed", VerificationStatus: "not_assessed", Error: "adapter token environment variable is not set", ErrorClass: "adapter_auth_configuration", Retryable: false}, nil
		}
		httpReq.Header.Set("Authorization", "Bearer "+token)
	}
	resp, err := e.httpClient.Do(httpReq)
	if err != nil {
		return model.AdapterResult{Status: "failed", VerificationStatus: "not_assessed", Error: err.Error(), ErrorClass: "adapter_transport", Retryable: true}, nil
	}
	defer resp.Body.Close()
	data, err := io.ReadAll(io.LimitReader(resp.Body, 4*1024*1024))
	if err != nil {
		return model.AdapterResult{Status: "failed", VerificationStatus: "not_assessed", Error: err.Error(), ErrorClass: "adapter_response_read", Retryable: true}, nil
	}
	if resp.StatusCode < 200 || resp.StatusCode >= 300 {
		retryable := resp.StatusCode == http.StatusTooManyRequests || resp.StatusCode == http.StatusRequestTimeout || resp.StatusCode >= 500
		return model.AdapterResult{Status: "failed", VerificationStatus: "not_assessed", Error: fmt.Sprintf("adapter returned HTTP %d: %s", resp.StatusCode, strings.TrimSpace(string(data))), ErrorClass: fmt.Sprintf("adapter_http_%d", resp.StatusCode), Retryable: retryable}, nil
	}
	var result model.AdapterResult
	if err := json.Unmarshal(data, &result); err != nil {
		return model.AdapterResult{Status: "failed", VerificationStatus: "not_assessed", Error: "invalid adapter response: " + err.Error(), ErrorClass: "adapter_protocol", Retryable: false}, nil
	}
	if result.Status != "implemented" && result.Status != "partially_implemented" && result.Status != "blocked" && result.Status != "failed" {
		return model.AdapterResult{Status: "failed", VerificationStatus: "not_assessed", Error: fmt.Sprintf("adapter returned unsupported status %q", result.Status), ErrorClass: "adapter_protocol", Retryable: false}, nil
	}
	if result.VerificationStatus == "" {
		result.VerificationStatus = "not_assessed"
	}
	return result, nil
}
func (e *Engine) findStep(runID, stepID string) (*model.Step, bool) {
	r, ok := e.log.GetRun(runID)
	if !ok {
		return nil, false
	}
	s, ok := r.Steps[stepID]
	return s, ok
}

func (e *Engine) finish(runID, stepID string, result model.AdapterResult, dispatchErr error) {
	e.mu.Lock()
	defer e.mu.Unlock()
	r, ok := e.log.GetRun(runID)
	if !ok {
		return
	}
	s, ok := r.Steps[stepID]
	if !ok || s.Status != "running" {
		return
	}
	now := time.Now().UTC()
	s.UpdatedAt = now
	if dispatchErr != nil {
		result.Status = "failed"
		result.Error = dispatchErr.Error()
		result.ErrorClass = "adapter_transport_or_protocol"
		result.Retryable = true
	}
	s.ImplementationStatus = result.ImplementationStatus
	if s.ImplementationStatus == "" {
		if result.Status == "implemented" {
			s.ImplementationStatus = "implemented"
		} else if result.Status == "partially_implemented" {
			s.ImplementationStatus = "partially_implemented"
		} else if result.Status == "blocked" {
			s.ImplementationStatus = "blocked"
		} else {
			s.ImplementationStatus = "not_completed"
		}
	}
	s.VerificationStatus = result.VerificationStatus
	if s.VerificationStatus == "" {
		s.VerificationStatus = "not_assessed"
	}
	s.HandoffStatus = result.HandoffStatus
	s.Output = result.Output
	s.ArtifactRefs = result.ArtifactRefs
	s.ValidationRefs = result.ValidationRefs
	s.LastError = result.Error
	s.ErrorClass = result.ErrorClass
	eventType := "work_package.completed"
	reason := "Adapter returned implementation result"
	switch result.Status {
	case "implemented":
		if s.WorkPackage.HandoffRequired && s.HandoffStatus != "accepted" {
			s.Status = "blocked"
			s.LastError = "required handoff was not accepted"
			eventType = "work_package.handoff_blocked"
		} else if s.WorkPackage.RequiresVerified && s.VerificationStatus != "verified" {
			s.Status = "blocked"
			s.LastError = "WorkPackage requires verified output but adapter did not provide it"
			eventType = "work_package.verification_blocked"
		} else {
			s.Status = "succeeded"
			s.TransitionReason = "Adapter reported implementation; runtime accepted configured handoff and verification conditions"
			s.CompletedAt = &now
		}
	case "partially_implemented":
		s.Status = "partial"
		s.TransitionReason = "Adapter reported partially implemented result"
		s.CompletedAt = &now
		eventType = "work_package.partially_completed"
	case "blocked":
		s.Status = "blocked"
		s.TransitionReason = "Adapter reported blocked result"
		s.CompletedAt = &now
		eventType = "work_package.blocked"
	case "failed":
		safeRetry := result.Retryable && s.Attempts < s.WorkPackage.MaxAttempts && safeRetryOperations(s.WorkPackage.Operations)
		if safeRetry {
			delay := time.Duration(1<<min(s.Attempts-1, 6)) * time.Second
			retryAt := now.Add(delay)
			s.Status = "retry_wait"
			s.TransitionReason = "Retryable failure; retry scheduled within WorkPackage attempt limit"
			s.RetryAt = &retryAt
			eventType = "work_package.retry_scheduled"
			reason = "Retryable failure; bounded exponential backoff scheduled"
		} else {
			s.Status = "failed"
			s.TransitionReason = "Failure is not retryable or retry limit exhausted"
			s.CompletedAt = &now
			eventType = "work_package.failed"
		}
	}
	r.UpdatedAt = now
	e.refreshReadiness(r)
	e.updateRunStatus(r)
	setRunCompletionTime(r, now)
	_ = e.appendEvent(model.Event{Timestamp: now, Type: eventType, Actor: "runtime", Reason: reason, RunID: runID, StepID: stepID}, r)
}
func timePtr(t time.Time) *time.Time { return &t }

func setRunCompletionTime(r *model.Run, now time.Time) {
	switch r.Status {
	case "completed", "partially_completed", "blocked", "failed", "cancelled":
		if r.CompletedAt == nil {
			t := now
			r.CompletedAt = &t
		}
	default:
		r.CompletedAt = nil
	}
}

func isRequired(wp model.WorkPackage) bool { return wp.Required == nil || *wp.Required }

func safeRetryOperations(ops []string) bool {
	for _, op := range ops {
		if op == "external_or_publish" || op == "deploy" || op == "delete" {
			return false
		}
	}
	return true
}
func min(a, b int) int {
	if a < b {
		return a
	}
	return b
}

func (e *Engine) updateRunStatus(r *model.Run) {
	defer setRunCompletionTime(r, time.Now().UTC())
	if r.CancelRequested {
		active := false
		for _, s := range r.Steps {
			if s.Status == "running" {
				active = true
			}
		}
		if !active {
			r.Status = "cancelled"
		}
		return
	}
	allDone := true
	anyPartial := false
	anyFailed := false
	anyBlocked := false
	anyRunning := false
	anyReady := false
	for _, s := range r.Steps {
		switch s.Status {
		case "succeeded":
		case "partial":
			anyPartial = true
			if isRequired(s.WorkPackage) {
				allDone = false
			}
		case "failed":
			anyFailed = true
			if isRequired(s.WorkPackage) {
				allDone = false
			}
		case "blocked":
			anyBlocked = true
			if isRequired(s.WorkPackage) {
				allDone = false
			}
		case "running":
			anyRunning = true
			allDone = false
		case "ready":
			anyReady = true
			allDone = false
		default:
			allDone = false
		}
	}
	if allDone {
		if anyPartial || anyFailed || anyBlocked {
			r.Status = "partially_completed"
		} else {
			r.Status = "completed"
		}
		return
	}
	if anyRunning || anyReady {
		r.Status = "running"
		return
	}
	if anyFailed {
		r.Status = "failed"
		return
	}
	if anyBlocked {
		r.Status = "blocked"
		return
	}
	if anyPartial {
		r.Status = "partially_completed"
		return
	}
	r.Status = "waiting"
}
func (e *Engine) allTerminal(r *model.Run) bool {
	for _, s := range r.Steps {
		if s.Status == "pending" || s.Status == "ready" || s.Status == "running" || s.Status == "retry_wait" {
			return false
		}
	}
	return true
}

func (e *Engine) GetRun(id string) (*model.Run, bool) { return e.log.GetRun(id) }
func (e *Engine) ListRuns() []*model.Run              { return e.log.ListRuns() }
func (e *Engine) Events(id string) []model.Event      { return e.log.Events(id) }
func (e *Engine) CancelRun(id, reason string) (*model.Run, error) {
	e.mu.Lock()
	defer e.mu.Unlock()
	r, ok := e.log.GetRun(id)
	if !ok {
		return nil, errors.New("workflow run not found")
	}
	if r.Status == "completed" || r.Status == "failed" || r.Status == "cancelled" {
		return r, errors.New("terminal workflow run cannot be cancelled")
	}
	now := time.Now().UTC()
	r.CancelRequested = true
	for _, s := range r.Steps {
		if s.Status == "pending" || s.Status == "ready" || s.Status == "retry_wait" {
			s.Status = "cancelled"
			s.TransitionReason = "Cancellation requested before dispatch"
			s.CompletedAt = &now
			s.UpdatedAt = now
		}
	}
	e.updateRunStatus(r)
	r.UpdatedAt = now
	if err := e.appendEvent(model.Event{Timestamp: now, Type: "workflow_run.cancel_requested", Actor: "api", Reason: reason, RunID: id}, r); err != nil {
		return nil, err
	}
	return r, nil
}

// RestartForTests is not exported by the service API; used to exercise journal recovery.
func (e *Engine) RecoverForTests() { e.recover() }
