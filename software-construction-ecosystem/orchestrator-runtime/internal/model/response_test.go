package model

import (
	"encoding/json"
	"strings"
	"testing"
	"time"
)

func TestWorkflowRunResponseIsVersionedAndRedactsPayload(t *testing.T) {
	now := time.Date(2026, 12, 20, 10, 0, 0, 0, time.UTC)
	run := &Run{
		WorkflowRunID: "WR-0123456789ABCDEF",
		TraceID:       "trace-1",
		Plan: Plan{
			PlanID: "OP-1", PlanVersion: "1.0.0", ProjectContextRef: "PROJECT-1",
			WorkPackages: []string{"WP-1"}, ApprovalRefs: []string{"APPROVAL-1"},
		},
		Status: "completed", CreatedAt: now, StartedAt: &now, CompletedAt: &now,
		Steps: map[string]*Step{
			"WP-1": {
				WorkPackage: WorkPackage{ID: "WP-1", SkillID: "backend-construction-engineer", SkillVersion: "0.1.0", Payload: json.RawMessage(`{"private_instruction":"do-not-expose"}`)},
				Status:      "succeeded", Attempts: 2, ImplementationStatus: "implemented",
				VerificationStatus: "not_assessed", HandoffStatus: "accepted",
				TransitionReason: "adapter result accepted", ArtifactRefs: []string{"artifact://1"},
			},
		},
	}
	response := ToWorkflowRunResponse(run)
	if response.ContractVersion != "2.0.0" || response.ContractID != "software-construction.WorkflowRun" {
		t.Fatalf("unexpected contract identity: %s@%s", response.ContractID, response.ContractVersion)
	}
	if len(response.StepRecords) != 1 || response.StepRecords[0].Status != "implemented" || response.StepRecords[0].ExecutionState != "succeeded" {
		t.Fatalf("unexpected step projection: %#v", response.StepRecords)
	}
	if response.AttemptCount != 2 {
		t.Fatalf("attempt_count = %d, want 2", response.AttemptCount)
	}
	encoded, err := json.Marshal(response)
	if err != nil {
		t.Fatal(err)
	}
	if strings.Contains(string(encoded), "private_instruction") || strings.Contains(string(encoded), "Payload") {
		t.Fatalf("public response leaked internal WorkPackage payload: %s", encoded)
	}
}
