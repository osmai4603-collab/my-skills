package api

import (
	"net/http"
	"net/http/httptest"
	"strings"
	"testing"
	"time"

	"github.com/software-construction/orchestrator-runtime/internal/engine"
	"github.com/software-construction/orchestrator-runtime/internal/model"
	"github.com/software-construction/orchestrator-runtime/internal/store"
)

func TestAPIRequiresBearerTokenForVersionedRoutes(t *testing.T) {
	log, err := store.Open(t.TempDir())
	if err != nil {
		t.Fatal(err)
	}
	defer log.Close()
	srv := New(engine.New(log, nil, 1, time.Second, false), "test-secret")
	req := httptest.NewRequest(http.MethodGet, "/v1/runs", nil)
	rec := httptest.NewRecorder()
	srv.Handler().ServeHTTP(rec, req)
	if rec.Code != http.StatusUnauthorized {
		t.Fatalf("status = %d, want 401", rec.Code)
	}
}

func TestHealthEndpointDoesNotRequireBearerToken(t *testing.T) {
	log, err := store.Open(t.TempDir())
	if err != nil {
		t.Fatal(err)
	}
	defer log.Close()
	srv := New(engine.New(log, nil, 1, time.Second, false), "test-secret")
	req := httptest.NewRequest(http.MethodGet, "/healthz", nil)
	rec := httptest.NewRecorder()
	srv.Handler().ServeHTTP(rec, req)
	if rec.Code != http.StatusOK {
		t.Fatalf("status = %d, want 200", rec.Code)
	}
}

func TestReadinessFailsClosedAfterJournalError(t *testing.T) {
	log, err := store.Open(t.TempDir())
	if err != nil {
		t.Fatal(err)
	}
	if err := log.Close(); err != nil {
		t.Fatal(err)
	}
	eng := engine.New(log, nil, 1, time.Second, false)
	required := true
	_, createErr := eng.CreateRun(model.CreateRunRequest{
		Plan: model.Plan{
			ContractID: "software-construction.OrchestrationPlan", ContractVersion: "1.0.0",
			PlanID: "OP-READINESS-001", PlanVersion: "1.0.0", ProjectContextRef: "PROJECT-1",
			RequestedOutcome: "exercise readiness", ExecutionMode: "plan_only", ProjectMode: "greenfield",
			Scope:          model.Scope{InScope: []string{"test"}, OutOfScope: []string{}, AllowedOperations: []string{"read"}},
			SelectedSkills: []model.SelectedSkill{{SkillID: "test.skill", SkillVersion: "1.0.0", SelectionRationale: "test"}},
			WorkPackages:   []string{"WP-1"}, DependencyEdges: []model.DependencyEdge{}, AcceptancePolicy: []string{"test"}, Status: "validated",
		},
		WorkPackages: []model.WorkPackage{{ID: "WP-1", SkillID: "test.skill", SkillVersion: "1.0.0", Operations: []string{"read"}, Required: &required}},
	})
	if createErr == nil || eng.Health() == nil {
		t.Fatal("expected journal failure to mark runtime unhealthy")
	}
	srv := New(eng, "test-secret")
	req := httptest.NewRequest(http.MethodGet, "/readyz", nil)
	rec := httptest.NewRecorder()
	srv.Handler().ServeHTTP(rec, req)
	if rec.Code != http.StatusServiceUnavailable {
		t.Fatalf("status = %d, want 503 when journal is closed", rec.Code)
	}
}

func TestBearerSchemeIsCaseInsensitive(t *testing.T) {
	log, err := store.Open(t.TempDir())
	if err != nil {
		t.Fatal(err)
	}
	defer log.Close()
	srv := New(engine.New(log, nil, 1, time.Second, false), "test-secret")
	req := httptest.NewRequest(http.MethodGet, "/v1/runs", nil)
	req.Header.Set("Authorization", "bEaReR test-secret")
	rec := httptest.NewRecorder()
	srv.Handler().ServeHTTP(rec, req)
	if rec.Code != http.StatusOK {
		t.Fatalf("status = %d, want 200 for case-insensitive Bearer scheme", rec.Code)
	}
}

func TestMalformedCancellationBodyDoesNotTriggerSideEffect(t *testing.T) {
	log, err := store.Open(t.TempDir())
	if err != nil {
		t.Fatal(err)
	}
	defer log.Close()
	eng := engine.New(log, nil, 1, time.Second, false)
	required := true
	run, err := eng.CreateRun(model.CreateRunRequest{
		Plan: model.Plan{
			ContractID: "software-construction.OrchestrationPlan", ContractVersion: "1.0.0",
			PlanID: "OP-CANCEL-INPUT-001", PlanVersion: "1.0.0", ProjectContextRef: "PROJECT-CANCEL",
			RequestedOutcome: "verify cancellation input validation", ExecutionMode: "plan_only", ProjectMode: "greenfield",
			Scope:          model.Scope{InScope: []string{"test"}, OutOfScope: []string{}, AllowedOperations: []string{"read"}},
			SelectedSkills: []model.SelectedSkill{{SkillID: "test.skill", SkillVersion: "1.0.0", SelectionRationale: "test"}},
			WorkPackages:   []string{"WP-1"}, DependencyEdges: []model.DependencyEdge{}, AcceptancePolicy: []string{"test"}, Status: "validated",
		},
		WorkPackages: []model.WorkPackage{{ID: "WP-1", SkillID: "test.skill", SkillVersion: "1.0.0", Operations: []string{"read"}, Required: &required}},
	})
	if err != nil {
		t.Fatal(err)
	}
	srv := New(eng, "test-secret")
	req := httptest.NewRequest(http.MethodPost, "/v1/runs/"+run.WorkflowRunID+"/cancel", strings.NewReader(`{"reason":`))
	req.Header.Set("Authorization", "Bearer test-secret")
	rec := httptest.NewRecorder()
	srv.Handler().ServeHTTP(rec, req)
	if rec.Code != http.StatusBadRequest {
		t.Fatalf("status = %d, want 400 for malformed JSON", rec.Code)
	}
	current, ok := eng.GetRun(run.WorkflowRunID)
	if !ok {
		t.Fatal("run disappeared")
	}
	if current.CancelRequested {
		t.Fatal("malformed cancellation request must not trigger cancellation")
	}
}

func TestCancellationRejectsUnknownFields(t *testing.T) {
	log, err := store.Open(t.TempDir())
	if err != nil {
		t.Fatal(err)
	}
	defer log.Close()
	eng := engine.New(log, nil, 1, time.Second, false)
	required := true
	run, err := eng.CreateRun(model.CreateRunRequest{
		Plan: model.Plan{
			ContractID: "software-construction.OrchestrationPlan", ContractVersion: "1.0.0",
			PlanID: "OP-CANCEL-UNKNOWN-001", PlanVersion: "1.0.0", ProjectContextRef: "PROJECT-CANCEL",
			RequestedOutcome: "verify strict cancellation schema", ExecutionMode: "plan_only", ProjectMode: "greenfield",
			Scope:          model.Scope{InScope: []string{"test"}, OutOfScope: []string{}, AllowedOperations: []string{"read"}},
			SelectedSkills: []model.SelectedSkill{{SkillID: "test.skill", SkillVersion: "1.0.0", SelectionRationale: "test"}},
			WorkPackages:   []string{"WP-1"}, DependencyEdges: []model.DependencyEdge{}, AcceptancePolicy: []string{"test"}, Status: "validated",
		},
		WorkPackages: []model.WorkPackage{{ID: "WP-1", SkillID: "test.skill", SkillVersion: "1.0.0", Operations: []string{"read"}, Required: &required}},
	})
	if err != nil {
		t.Fatal(err)
	}
	srv := New(eng, "test-secret")
	req := httptest.NewRequest(http.MethodPost, "/v1/runs/"+run.WorkflowRunID+"/cancel", strings.NewReader(`{"reason":"stop","unexpected":true}`))
	req.Header.Set("Authorization", "Bearer test-secret")
	rec := httptest.NewRecorder()
	srv.Handler().ServeHTTP(rec, req)
	if rec.Code != http.StatusBadRequest {
		t.Fatalf("status = %d, want 400 for unknown request field", rec.Code)
	}
	current, _ := eng.GetRun(run.WorkflowRunID)
	if current.CancelRequested {
		t.Fatal("unknown-field cancellation request must not trigger cancellation")
	}
}

func TestDecodeJSONRejectsTrailingJSONValue(t *testing.T) {
	req := httptest.NewRequest(http.MethodPost, "/v1/example", strings.NewReader(`{} {}`))
	var payload struct{}
	if err := decodeJSON(req, &payload); err == nil {
		t.Fatal("expected trailing JSON value to be rejected")
	}
}

func TestDecodeJSONRejectsOversizedBody(t *testing.T) {
	body := strings.NewReader(strings.Repeat("x", 8*1024*1024+1))
	req := httptest.NewRequest(http.MethodPost, "/v1/example", body)
	var payload struct{}
	if err := decodeJSON(req, &payload); err == nil {
		t.Fatal("expected request above the 8 MiB limit to be rejected")
	}
}
