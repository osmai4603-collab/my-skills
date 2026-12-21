package api

import (
	"net/http"
	"net/http/httptest"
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
