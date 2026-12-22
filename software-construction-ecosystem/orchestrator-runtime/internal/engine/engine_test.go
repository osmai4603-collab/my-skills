package engine

import (
	"context"
	"encoding/json"
	"net/http"
	"net/http/httptest"
	"path/filepath"
	"sync"
	"testing"
	"time"

	"github.com/software-construction/orchestrator-runtime/internal/model"
	"github.com/software-construction/orchestrator-runtime/internal/registry"
	"github.com/software-construction/orchestrator-runtime/internal/store"
)

func boolPtr(v bool) *bool { return &v }

func baseRequest(endpoint string) model.CreateRunRequest {
	payload, _ := json.Marshal(map[string]string{"instruction": "test"})
	return model.CreateRunRequest{
		Plan:         model.Plan{ContractID: "software-construction.OrchestrationPlan", ContractVersion: "1.0.0", PlanID: "OP-TEST-001", PlanVersion: "1.0.0", ProjectContextRef: "PROJECT-TEST", RequestedOutcome: "exercise runtime", ExecutionMode: "execute", ProjectMode: "greenfield", Scope: model.Scope{InScope: []string{"test"}, OutOfScope: []string{}, AllowedOperations: []string{"read", "coordination_write"}}, SelectedSkills: []model.SelectedSkill{{SkillID: "test.skill-a", SkillVersion: "1.0.0", SelectionRationale: "test"}, {SkillID: "test.skill-b", SkillVersion: "1.0.0", SelectionRationale: "test"}}, AcceptancePolicy: []string{"test adapter acceptance"}, ApprovalRefs: []string{"APPROVAL-TEST-001"}, WorkPackages: []string{"WP-A", "WP-B"}, DependencyEdges: []model.DependencyEdge{{From: "WP-A", To: "WP-B", Type: "hard", Rationale: "B consumes A"}}, Status: "approved"},
		WorkPackages: []model.WorkPackage{{ID: "WP-A", SkillID: "test.skill-a", SkillVersion: "1.0.0", Payload: payload, Operations: []string{"read"}, WriteSet: []string{"artifact:a"}, Required: boolPtr(true), MaxAttempts: 2, TimeoutSeconds: 3}, {ID: "WP-B", SkillID: "test.skill-b", SkillVersion: "1.0.0", Payload: payload, Operations: []string{"read"}, WriteSet: []string{"artifact:b"}, Required: boolPtr(true), MaxAttempts: 2, TimeoutSeconds: 3}},
	}
}

func TestRuntimeDispatchesDependencyOrderAndPersists(t *testing.T) {
	var mu sync.Mutex
	order := []string{}
	adapter := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		var req model.AdapterRequest
		if err := json.NewDecoder(r.Body).Decode(&req); err != nil {
			t.Errorf("decode adapter request: %v", err)
			w.WriteHeader(400)
			return
		}
		mu.Lock()
		order = append(order, req.WorkPackageID)
		mu.Unlock()
		w.Header().Set("Content-Type", "application/json")
		_ = json.NewEncoder(w).Encode(model.AdapterResult{Status: "implemented", ImplementationStatus: "implemented", VerificationStatus: "verified", HandoffStatus: "accepted"})
	}))
	defer adapter.Close()
	dir := t.TempDir()
	log, err := store.Open(dir)
	if err != nil {
		t.Fatal(err)
	}
	registry := map[string]model.SkillConfig{
		"test.skill-a@1.0.0": {SkillID: "test.skill-a", SkillVersion: "1.0.0", Status: "approved", CapabilityStatus: "evaluated_for_profiles", Endpoint: adapter.URL, Enabled: true},
		"test.skill-b@1.0.0": {SkillID: "test.skill-b", SkillVersion: "1.0.0", Status: "approved", CapabilityStatus: "evaluated_for_profiles", Endpoint: adapter.URL, Enabled: true},
	}
	e := New(log, registry, 2, 10*time.Millisecond, true)
	req := baseRequest(adapter.URL)
	run, err := e.CreateRun(req)
	if err != nil {
		t.Fatal(err)
	}
	ctx, cancel := context.WithCancel(context.Background())
	defer cancel()
	e.Start(ctx)
	deadline := time.Now().Add(3 * time.Second)
	for time.Now().Before(deadline) {
		r, _ := e.GetRun(run.WorkflowRunID)
		if r.Status == "completed" {
			break
		}
		time.Sleep(10 * time.Millisecond)
	}
	final, ok := e.GetRun(run.WorkflowRunID)
	if !ok {
		t.Fatal("run lost")
	}
	if final.Status != "completed" {
		t.Fatalf("run status = %s", final.Status)
	}
	if final.StartedAt == nil || final.CompletedAt == nil {
		t.Fatalf("run lifecycle timestamps missing: started=%v completed=%v", final.StartedAt, final.CompletedAt)
	}
	if final.Steps["WP-A"].TransitionReason == "" || final.Steps["WP-B"].TransitionReason == "" {
		t.Fatal("step transition reasons must be persisted")
	}
	mu.Lock()
	got := append([]string(nil), order...)
	mu.Unlock()
	if len(got) != 2 || got[0] != "WP-A" || got[1] != "WP-B" {
		t.Fatalf("dispatch order = %#v", got)
	}
	if err := log.Close(); err != nil {
		t.Fatal(err)
	}
	reopened, err := store.Open(filepath.Clean(dir))
	if err != nil {
		t.Fatal(err)
	}
	defer reopened.Close()
	persisted, ok := reopened.GetRun(run.WorkflowRunID)
	if !ok || persisted.Status != "completed" {
		t.Fatal("completed run was not recovered from event journal")
	}
}

func TestRejectsUnapprovedOrUnevaluatedSkill(t *testing.T) {
	req := baseRequest("https://example.invalid")
	registry := map[string]model.SkillConfig{"test.skill-a@1.0.0": {SkillID: "test.skill-a", SkillVersion: "1.0.0", Status: "draft", CapabilityStatus: "not_assessed", Endpoint: "https://example.invalid", Enabled: true}, "test.skill-b@1.0.0": {SkillID: "test.skill-b", SkillVersion: "1.0.0", Status: "approved", CapabilityStatus: "evaluated_for_profiles", Endpoint: "https://example.invalid", Enabled: true}}
	if err := ValidateRequest(req, registry, false); err == nil {
		t.Fatal("expected skill readiness rejection")
	}
}

func TestRejectsDependencyCycle(t *testing.T) {
	req := baseRequest("https://example.invalid")
	req.Plan.DependencyEdges = append(req.Plan.DependencyEdges, model.DependencyEdge{From: "WP-B", To: "WP-A", Type: "hard", Rationale: "cycle"})
	registry := map[string]model.SkillConfig{"test.skill-a@1.0.0": {SkillID: "test.skill-a", SkillVersion: "1.0.0", Status: "approved", CapabilityStatus: "evaluated_for_profiles", Endpoint: "https://example.invalid", Enabled: true}, "test.skill-b@1.0.0": {SkillID: "test.skill-b", SkillVersion: "1.0.0", Status: "approved", CapabilityStatus: "evaluated_for_profiles", Endpoint: "https://example.invalid", Enabled: true}}
	if err := ValidateRequest(req, registry, false); err == nil {
		t.Fatal("expected cycle rejection")
	}
}

func TestDeniesProductionOperations(t *testing.T) {
	req := baseRequest("https://example.invalid")
	req.Plan.Scope.AllowedOperations = []string{"deploy"}
	if err := ValidateRequest(req, nil, false); err == nil {
		t.Fatal("expected unsupported operation rejection")
	}
}

func TestRecoveryRequeuesInFlightStep(t *testing.T) {
	dir := t.TempDir()
	log, err := store.Open(dir)
	if err != nil {
		t.Fatal(err)
	}
	registry := map[string]model.SkillConfig{
		"test.skill-a@1.0.0": {SkillID: "test.skill-a", SkillVersion: "1.0.0", Status: "approved", CapabilityStatus: "evaluated_for_profiles", Endpoint: "https://adapter.example", Enabled: true},
		"test.skill-b@1.0.0": {SkillID: "test.skill-b", SkillVersion: "1.0.0", Status: "approved", CapabilityStatus: "evaluated_for_profiles", Endpoint: "https://adapter.example", Enabled: true},
	}
	e := New(log, registry, 1, 10*time.Millisecond, false)
	req := baseRequest("https://adapter.example")
	run, err := e.CreateRun(req)
	if err != nil {
		t.Fatal(err)
	}
	snapshot, ok := log.GetRun(run.WorkflowRunID)
	if !ok {
		t.Fatal("run missing")
	}
	now := time.Now().UTC()
	snapshot.Status = "running"
	snapshot.Steps["WP-A"].Status = "running"
	snapshot.Steps["WP-A"].Attempts = 1
	snapshot.Steps["WP-A"].StartedAt = &now
	if err := log.Append(model.Event{Timestamp: now, Type: "test.inflight", Actor: "test", RunID: run.WorkflowRunID}, snapshot); err != nil {
		t.Fatal(err)
	}
	if err := log.Close(); err != nil {
		t.Fatal(err)
	}

	reopened, err := store.Open(dir)
	if err != nil {
		t.Fatal(err)
	}
	defer reopened.Close()
	recoveredEngine := New(reopened, registry, 1, 10*time.Millisecond, false)
	recoveredEngine.RecoverForTests()
	recovered, ok := recoveredEngine.GetRun(run.WorkflowRunID)
	if !ok {
		t.Fatal("recovered run missing")
	}
	if recovered.Steps["WP-A"].Status != "ready" {
		t.Fatalf("in-flight step state = %s, want ready", recovered.Steps["WP-A"].Status)
	}
	if recovered.Steps["WP-A"].Attempts != 1 {
		t.Fatalf("attempt count changed during recovery: %d", recovered.Steps["WP-A"].Attempts)
	}
	found := false
	for _, ev := range recoveredEngine.Events(run.WorkflowRunID) {
		if ev.Type == "workflow_run.recovered" {
			found = true
		}
	}
	if !found {
		t.Fatal("recovery event not recorded")
	}
}

func TestRetryUsesStableIdempotencyKey(t *testing.T) {
	var mu sync.Mutex
	keys := []string{}
	calls := 0
	adapter := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		mu.Lock()
		defer mu.Unlock()
		keys = append(keys, r.Header.Get("X-Idempotency-Key"))
		calls++
		w.Header().Set("Content-Type", "application/json")
		if calls == 1 {
			_ = json.NewEncoder(w).Encode(model.AdapterResult{Status: "failed", Error: "temporary", ErrorClass: "transient", Retryable: true, VerificationStatus: "not_assessed"})
			return
		}
		_ = json.NewEncoder(w).Encode(model.AdapterResult{Status: "implemented", ImplementationStatus: "implemented", VerificationStatus: "verified"})
	}))
	defer adapter.Close()

	req := baseRequest(adapter.URL)
	req.Plan.WorkPackages = []string{"WP-A"}
	req.Plan.SelectedSkills = []model.SelectedSkill{{SkillID: "test.skill-a", SkillVersion: "1.0.0", SelectionRationale: "retry test"}}
	req.Plan.DependencyEdges = []model.DependencyEdge{}
	req.WorkPackages = req.WorkPackages[:1]
	req.WorkPackages[0].MaxAttempts = 2
	log, err := store.Open(t.TempDir())
	if err != nil {
		t.Fatal(err)
	}
	defer log.Close()
	registry := map[string]model.SkillConfig{"test.skill-a@1.0.0": {SkillID: "test.skill-a", SkillVersion: "1.0.0", Status: "approved", CapabilityStatus: "evaluated_for_profiles", Endpoint: adapter.URL, Enabled: true}}
	e := New(log, registry, 1, 10*time.Millisecond, true)
	run, err := e.CreateRun(req)
	if err != nil {
		t.Fatal(err)
	}
	ctx, cancel := context.WithCancel(context.Background())
	defer cancel()
	e.Start(ctx)
	deadline := time.Now().Add(4 * time.Second)
	for time.Now().Before(deadline) {
		current, _ := e.GetRun(run.WorkflowRunID)
		if current.Status == "completed" || current.Status == "failed" {
			break
		}
		time.Sleep(20 * time.Millisecond)
	}
	current, _ := e.GetRun(run.WorkflowRunID)
	if current.Status != "completed" {
		t.Fatalf("run status after retry = %s", current.Status)
	}
	mu.Lock()
	defer mu.Unlock()
	if len(keys) != 2 {
		t.Fatalf("adapter calls = %d, want 2", len(keys))
	}
	if keys[0] == "" || keys[0] != keys[1] {
		t.Fatalf("idempotency keys differ: %#v", keys)
	}
	if current.Steps["WP-A"].Attempts != 2 {
		t.Fatalf("attempt count = %d, want 2", current.Steps["WP-A"].Attempts)
	}
}

func TestOverlappingWriteSetsAreSerialized(t *testing.T) {
	var mu sync.Mutex
	started := make(chan string, 2)
	releaseFirst := make(chan struct{})
	calls := 0
	adapter := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		var req model.AdapterRequest
		if err := json.NewDecoder(r.Body).Decode(&req); err != nil {
			t.Errorf("decode: %v", err)
			w.WriteHeader(400)
			return
		}
		mu.Lock()
		calls++
		n := calls
		mu.Unlock()
		started <- req.WorkPackageID
		if n == 1 {
			<-releaseFirst
		}
		w.Header().Set("Content-Type", "application/json")
		_ = json.NewEncoder(w).Encode(model.AdapterResult{Status: "implemented", ImplementationStatus: "implemented", VerificationStatus: "verified"})
	}))
	defer adapter.Close()

	req := baseRequest(adapter.URL)
	req.Plan.WorkPackages = []string{"WP-A", "WP-B"}
	req.Plan.SelectedSkills = []model.SelectedSkill{{SkillID: "test.skill-a", SkillVersion: "1.0.0", SelectionRationale: "shared adapter"}}
	req.Plan.DependencyEdges = []model.DependencyEdge{}
	req.WorkPackages = []model.WorkPackage{
		{ID: "WP-A", SkillID: "test.skill-a", SkillVersion: "1.0.0", Payload: json.RawMessage(`{"task":"a"}`), Operations: []string{"read"}, WriteSet: []string{"src/"}, Required: boolPtr(true), MaxAttempts: 1, TimeoutSeconds: 3},
		{ID: "WP-B", SkillID: "test.skill-a", SkillVersion: "1.0.0", Payload: json.RawMessage(`{"task":"b"}`), Operations: []string{"read"}, WriteSet: []string{"src/backend/"}, Required: boolPtr(true), MaxAttempts: 1, TimeoutSeconds: 3},
	}
	log, err := store.Open(t.TempDir())
	if err != nil {
		t.Fatal(err)
	}
	defer log.Close()
	registry := map[string]model.SkillConfig{"test.skill-a@1.0.0": {SkillID: "test.skill-a", SkillVersion: "1.0.0", Status: "approved", CapabilityStatus: "evaluated_for_profiles", Endpoint: adapter.URL, Enabled: true}}
	e := New(log, registry, 2, 10*time.Millisecond, true)
	run, err := e.CreateRun(req)
	if err != nil {
		t.Fatal(err)
	}
	ctx, cancel := context.WithCancel(context.Background())
	defer cancel()
	e.Start(ctx)
	select {
	case first := <-started:
		if first != "WP-A" {
			t.Fatalf("first started = %s", first)
		}
	case <-time.After(time.Second):
		t.Fatal("first WorkPackage did not start")
	}
	select {
	case second := <-started:
		t.Fatalf("overlapping WorkPackage started concurrently: %s", second)
	case <-time.After(150 * time.Millisecond):
	}
	close(releaseFirst)
	select {
	case second := <-started:
		if second != "WP-B" {
			t.Fatalf("second started = %s", second)
		}
	case <-time.After(time.Second):
		t.Fatal("second WorkPackage did not start after lock release")
	}
	deadline := time.Now().Add(2 * time.Second)
	for time.Now().Before(deadline) {
		current, _ := e.GetRun(run.WorkflowRunID)
		if current.Status == "completed" {
			return
		}
		time.Sleep(10 * time.Millisecond)
	}
	current, _ := e.GetRun(run.WorkflowRunID)
	t.Fatalf("run did not complete: %s", current.Status)
}

func TestJournalFailureMarksEngineNotReady(t *testing.T) {
	log, err := store.Open(t.TempDir())
	if err != nil {
		t.Fatal(err)
	}
	if err := log.Close(); err != nil {
		t.Fatal(err)
	}
	e := New(log, nil, 1, 10*time.Millisecond, false)
	req := baseRequest("")
	req.Plan.ExecutionMode = "plan_only"
	req.Plan.Status = "validated"
	if _, err := e.CreateRun(req); err == nil {
		t.Fatal("expected journal append to fail after store close")
	}
	if e.Health() == nil {
		t.Fatal("engine must report not-ready after durable journal failure")
	}
}

// This fixture-only vertical slice verifies orchestration plumbing across three
// specialist identities. It does not execute the corresponding Markdown skills.
func TestThreeStageFixtureVerticalSlicePersistsAcceptedHandoffs(t *testing.T) {
	var mu sync.Mutex
	order := []string{}
	adapter := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		var req model.AdapterRequest
		if err := json.NewDecoder(r.Body).Decode(&req); err != nil {
			t.Errorf("decode adapter request: %v", err)
			w.WriteHeader(http.StatusBadRequest)
			return
		}
		mu.Lock()
		order = append(order, req.WorkPackageID)
		mu.Unlock()
		artifact := map[string]string{
			"WP-REQUIREMENTS": "artifact://requirements-baseline",
			"WP-DOMAIN":       "artifact://domain-model",
			"WP-ARCHITECTURE": "artifact://solution-architecture",
		}[req.WorkPackageID]
		output, _ := json.Marshal(map[string]string{"fixture": "test-adapter", "produced_artifact": artifact})
		_ = json.NewEncoder(w).Encode(model.AdapterResult{
			Status: "implemented", ImplementationStatus: "implemented", VerificationStatus: "verified",
			HandoffStatus: "accepted", Output: output, ArtifactRefs: []string{artifact},
			ValidationRefs: []string{"validation://fixture-contract-pass"},
		})
	}))
	defer adapter.Close()

	payload := func(consumes ...string) json.RawMessage {
		b, _ := json.Marshal(map[string]any{"fixture_only": true, "consumes": consumes})
		return b
	}
	req := baseRequest(adapter.URL)
	req.Plan.PlanID = "OP-VERTICAL-001"
	req.Plan.RequestedOutcome = "exercise a three-stage requirements-to-architecture handoff"
	req.Plan.WorkPackages = []string{"WP-REQUIREMENTS", "WP-DOMAIN", "WP-ARCHITECTURE"}
	req.Plan.SelectedSkills = []model.SelectedSkill{
		{SkillID: "test.requirements", SkillVersion: "1.0.0", SelectionRationale: "requirements stage"},
		{SkillID: "test.domain", SkillVersion: "1.0.0", SelectionRationale: "domain stage"},
		{SkillID: "test.architecture", SkillVersion: "1.0.0", SelectionRationale: "architecture stage"},
	}
	req.Plan.DependencyEdges = []model.DependencyEdge{
		{From: "WP-REQUIREMENTS", To: "WP-DOMAIN", Type: "hard", Rationale: "domain model consumes requirements baseline", ArtifactRefs: []string{"artifact://requirements-baseline"}},
		{From: "WP-DOMAIN", To: "WP-ARCHITECTURE", Type: "hard", Rationale: "architecture consumes domain model", ArtifactRefs: []string{"artifact://domain-model"}},
	}
	req.WorkPackages = []model.WorkPackage{
		{ID: "WP-REQUIREMENTS", SkillID: "test.requirements", SkillVersion: "1.0.0", Payload: payload(), Operations: []string{"read", "coordination_write"}, WriteSet: []string{"artifact:requirements"}, Required: boolPtr(true), HandoffRequired: true, RequiresVerified: true, MaxAttempts: 1, TimeoutSeconds: 3},
		{ID: "WP-DOMAIN", SkillID: "test.domain", SkillVersion: "1.0.0", Payload: payload("artifact://requirements-baseline"), Operations: []string{"read", "coordination_write"}, WriteSet: []string{"artifact:domain"}, Required: boolPtr(true), HandoffRequired: true, RequiresVerified: true, MaxAttempts: 1, TimeoutSeconds: 3},
		{ID: "WP-ARCHITECTURE", SkillID: "test.architecture", SkillVersion: "1.0.0", Payload: payload("artifact://requirements-baseline", "artifact://domain-model"), Operations: []string{"read", "coordination_write"}, WriteSet: []string{"artifact:architecture"}, Required: boolPtr(true), HandoffRequired: true, RequiresVerified: true, MaxAttempts: 1, TimeoutSeconds: 3},
	}
	log, err := store.Open(t.TempDir())
	if err != nil {
		t.Fatal(err)
	}
	defer log.Close()
	registry := map[string]model.SkillConfig{}
	for _, skill := range req.Plan.SelectedSkills {
		registry[skill.SkillID+"@"+skill.SkillVersion] = model.SkillConfig{SkillID: skill.SkillID, SkillVersion: skill.SkillVersion, Status: "approved", CapabilityStatus: "evaluated_for_profiles", Endpoint: adapter.URL, Enabled: true}
	}
	e := New(log, registry, 3, 10*time.Millisecond, true)
	run, err := e.CreateRun(req)
	if err != nil {
		t.Fatal(err)
	}
	ctx, cancel := context.WithCancel(context.Background())
	defer cancel()
	e.Start(ctx)
	deadline := time.Now().Add(4 * time.Second)
	for time.Now().Before(deadline) {
		current, _ := e.GetRun(run.WorkflowRunID)
		if current.Status == "completed" || current.Status == "failed" || current.Status == "blocked" {
			break
		}
		time.Sleep(10 * time.Millisecond)
	}
	final, ok := e.GetRun(run.WorkflowRunID)
	if !ok || final.Status != "completed" {
		t.Fatalf("vertical slice final status = %v", func() string {
			if final == nil {
				return "missing"
			}
			return final.Status
		}())
	}
	mu.Lock()
	got := append([]string(nil), order...)
	mu.Unlock()
	want := []string{"WP-REQUIREMENTS", "WP-DOMAIN", "WP-ARCHITECTURE"}
	if len(got) != len(want) {
		t.Fatalf("fixture adapter calls = %#v, want %#v", got, want)
	}
	for i := range want {
		if got[i] != want[i] {
			t.Fatalf("dispatch order = %#v, want %#v", got, want)
		}
		step := final.Steps[want[i]]
		if step.Status != "succeeded" || step.HandoffStatus != "accepted" || step.VerificationStatus != "verified" || len(step.ArtifactRefs) != 1 {
			t.Fatalf("step %s did not preserve implementation/verification/handoff evidence: %#v", want[i], step)
		}
	}
}

func TestNonRetryableAdapterFailureBlocksDownstreamWorkPackage(t *testing.T) {
	var mu sync.Mutex
	calls := []string{}
	adapter := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		var req model.AdapterRequest
		if err := json.NewDecoder(r.Body).Decode(&req); err != nil {
			t.Errorf("decode adapter request: %v", err)
			w.WriteHeader(http.StatusBadRequest)
			return
		}

		mu.Lock()
		calls = append(calls, req.WorkPackageID)
		mu.Unlock()
		if req.WorkPackageID == "WP-A" {
			_ = json.NewEncoder(w).Encode(model.AdapterResult{Status: "failed", VerificationStatus: "not_assessed", Error: "fixture fatal error", ErrorClass: "fixture_non_retryable", Retryable: false})
			return
		}
		_ = json.NewEncoder(w).Encode(model.AdapterResult{Status: "implemented", ImplementationStatus: "implemented", VerificationStatus: "verified"})
	}))
	defer adapter.Close()
	req := baseRequest(adapter.URL)
	req.Plan.PlanID = "OP-FAIL-CLOSED-001"
	req.WorkPackages = req.WorkPackages[:2]
	req.Plan.WorkPackages = []string{"WP-A", "WP-B"}
	req.Plan.SelectedSkills = []model.SelectedSkill{{SkillID: "test.skill-a", SkillVersion: "1.0.0", SelectionRationale: "failure test"}, {SkillID: "test.skill-b", SkillVersion: "1.0.0", SelectionRationale: "dependent test"}}
	req.Plan.DependencyEdges = []model.DependencyEdge{{From: "WP-A", To: "WP-B", Type: "hard", Rationale: "B cannot run without A"}}
	req.WorkPackages[0].MaxAttempts = 1
	req.WorkPackages[1].MaxAttempts = 1
	log, err := store.Open(t.TempDir())
	if err != nil {
		t.Fatal(err)
	}
	defer log.Close()
	registry := map[string]model.SkillConfig{
		"test.skill-a@1.0.0": {SkillID: "test.skill-a", SkillVersion: "1.0.0", Status: "approved", CapabilityStatus: "evaluated_for_profiles", Endpoint: adapter.URL, Enabled: true},
		"test.skill-b@1.0.0": {SkillID: "test.skill-b", SkillVersion: "1.0.0", Status: "approved", CapabilityStatus: "evaluated_for_profiles", Endpoint: adapter.URL, Enabled: true},
	}
	e := New(log, registry, 2, 10*time.Millisecond, true)
	run, err := e.CreateRun(req)
	if err != nil {
		t.Fatal(err)
	}
	ctx, cancel := context.WithCancel(context.Background())
	defer cancel()
	e.Start(ctx)
	deadline := time.Now().Add(3 * time.Second)
	for time.Now().Before(deadline) {
		current, _ := e.GetRun(run.WorkflowRunID)
		if current.Status == "failed" || current.Status == "blocked" {
			break
		}
		time.Sleep(10 * time.Millisecond)
	}
	final, ok := e.GetRun(run.WorkflowRunID)
	if !ok {
		t.Fatal("run disappeared")
	}
	if final.Steps["WP-A"].Status != "failed" || final.Steps["WP-B"].Status != "blocked" {
		t.Fatalf("expected failed prerequisite and blocked dependent; got A=%s B=%s run=%s", final.Steps["WP-A"].Status, final.Steps["WP-B"].Status, final.Status)
	}
	mu.Lock()
	got := append([]string(nil), calls...)
	mu.Unlock()
	if len(got) != 1 || got[0] != "WP-A" {
		t.Fatalf("adapter calls = %#v, dependent should not dispatch", got)
	}
}

func TestCreateRunRejectsRoleScopeEscapeAndDisabledRole(t *testing.T) {
	skillRegistry := map[string]model.SkillConfig{
		"test.skill-a@1.0.0": {SkillID: "test.skill-a", SkillVersion: "1.0.0", Status: "approved", CapabilityStatus: "evaluated_for_profiles", Endpoint: "https://example.invalid", Enabled: true},
		"test.skill-b@1.0.0": {SkillID: "test.skill-b", SkillVersion: "1.0.0", Status: "approved", CapabilityStatus: "evaluated_for_profiles", Endpoint: "https://example.invalid", Enabled: true},
	}
	tests := []struct {
		name      string
		enabled   bool
		status    string
		writeSet  []string
		wantError bool
	}{
		{name: "rejects out-of-scope write", enabled: true, status: "approved", writeSet: []string{"src/frontend/app.go"}, wantError: true},
		{name: "rejects disabled role", enabled: false, status: "draft", writeSet: []string{"src/backend/app.go"}, wantError: true},
		{name: "accepts authorized role write", enabled: true, status: "approved", writeSet: []string{"src/backend/app.go"}},
	}
	for _, test := range tests {
		t.Run(test.name, func(t *testing.T) {
			log, err := store.Open(t.TempDir())
			if err != nil {
				t.Fatal(err)
			}
			defer log.Close()
			roles := registry.RoleRegistry{Entries: map[string]registry.RoleRegistryEntry{
				"test-role-a": {
					RoleID: "test-role-a", Enabled: test.enabled, Status: test.status, WriteScope: []string{"src/backend/**"},
					Skills: []registry.RoleSkill{{SkillID: "test.skill-a"}},
				},
				"test-role-b": {
					RoleID: "test-role-b", Enabled: true, Status: "approved", WriteScope: []string{"src/backend/**"},
					Skills: []registry.RoleSkill{{SkillID: "test.skill-b"}},
				},
			}}
			e := NewWithRoleRegistry(log, skillRegistry, roles, 1, 10*time.Millisecond, true)
			req := baseRequest("https://example.invalid")
			req.WorkPackages[0].WriteSet = test.writeSet
			req.WorkPackages[1].WriteSet = []string{"src/backend/b.go"}
			if _, err := e.CreateRun(req); (err != nil) != test.wantError {
				t.Fatalf("CreateRun() error = %v, wantError %t", err, test.wantError)
			}
		})
	}
}

func TestRoleWriteScopesSerializeConcurrentDispatch(t *testing.T) {
	started := make(chan string, 2)
	release := make(chan struct{}, 2)
	defer close(release)
	var mu sync.Mutex
	active, maxActive := 0, 0
	adapter := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		var req model.AdapterRequest
		if err := json.NewDecoder(r.Body).Decode(&req); err != nil {
			t.Errorf("decode adapter request: %v", err)
			w.WriteHeader(http.StatusBadRequest)
			return
		}
		mu.Lock()
		active++
		if active > maxActive {
			maxActive = active
		}
		mu.Unlock()
		started <- req.WorkPackageID
		<-release
		mu.Lock()
		active--
		mu.Unlock()
		w.Header().Set("Content-Type", "application/json")
		_ = json.NewEncoder(w).Encode(model.AdapterResult{Status: "implemented", ImplementationStatus: "implemented", VerificationStatus: "verified"})
	}))
	defer adapter.Close()

	log, err := store.Open(t.TempDir())
	if err != nil {
		t.Fatal(err)
	}
	defer log.Close()
	skillRegistry := map[string]model.SkillConfig{
		"test.skill-a@1.0.0": {SkillID: "test.skill-a", SkillVersion: "1.0.0", Status: "approved", CapabilityStatus: "evaluated_for_profiles", Endpoint: adapter.URL, Enabled: true},
		"test.skill-b@1.0.0": {SkillID: "test.skill-b", SkillVersion: "1.0.0", Status: "approved", CapabilityStatus: "evaluated_for_profiles", Endpoint: adapter.URL, Enabled: true},
	}
	roles := registry.RoleRegistry{Entries: map[string]registry.RoleRegistryEntry{
		"test-role-a": {
			RoleID: "test-role-a", Enabled: true, Status: "approved", WriteScope: []string{"src/backend/**"},
			Skills: []registry.RoleSkill{{SkillID: "test.skill-a"}},
		},
		"test-role-b": {
			RoleID: "test-role-b", Enabled: true, Status: "approved", WriteScope: []string{"src/backend/**"},
			Skills: []registry.RoleSkill{{SkillID: "test.skill-b"}},
		},
	}}
	e := NewWithRoleRegistry(log, skillRegistry, roles, 2, 10*time.Millisecond, true)
	req := baseRequest(adapter.URL)
	req.Plan.DependencyEdges = []model.DependencyEdge{}
	req.WorkPackages[0].WriteSet = []string{"src/backend/a.go"}
	req.WorkPackages[1].WriteSet = []string{"src/backend/b.go"}
	run, err := e.CreateRun(req)
	if err != nil {
		t.Fatal(err)
	}
	ctx, cancel := context.WithCancel(context.Background())
	defer cancel()
	e.Start(ctx)
	select {
	case <-started:
	case <-time.After(time.Second):
		t.Fatal("first role-scoped WorkPackage did not start")
	}
	select {
	case second := <-started:
		t.Fatalf("overlapping role scope started concurrently at %s", second)
	case <-time.After(150 * time.Millisecond):
	}
	release <- struct{}{}
	select {
	case <-started:
	case <-time.After(time.Second):
		t.Fatal("second role-scoped WorkPackage did not start after the first completed")
	}
	release <- struct{}{}

	deadline := time.Now().Add(2 * time.Second)
	for time.Now().Before(deadline) {
		current, _ := e.GetRun(run.WorkflowRunID)
		if current.Status == "completed" {
			mu.Lock()
			gotMaxActive := maxActive
			mu.Unlock()
			if gotMaxActive != 1 {
				t.Fatalf("maximum concurrent role-scoped adapters = %d, want 1", gotMaxActive)
			}
			return
		}
		time.Sleep(10 * time.Millisecond)
	}
	current, _ := e.GetRun(run.WorkflowRunID)
	t.Fatalf("run did not complete: %s", current.Status)
}
