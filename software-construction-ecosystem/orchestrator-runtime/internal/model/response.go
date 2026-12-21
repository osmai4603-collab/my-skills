package model

import "time"

type QGResult struct {
	GateID          string `json:"gate_id"`
	OwnerSkillID    string `json:"owner_skill_id"`
	Status          string `json:"status"`
	SourceReportRef string `json:"source_report_ref"`
}

type StepRecord struct {
	StepID               string   `json:"step_id"`
	WorkPackageID        string   `json:"work_package_id"`
	OwnerSkillID         string   `json:"owner_skill_id"`
	OwnerSkillVersion    string   `json:"owner_skill_version,omitempty"`
	Status               string   `json:"status"`
	ExecutionState       string   `json:"execution_state"`
	ImplementationStatus string   `json:"implementation_status"`
	VerificationStatus   string   `json:"verification_status"`
	HandoffStatus        string   `json:"handoff_status"`
	Attempts             int      `json:"attempts"`
	HandoffRefs          []string `json:"handoff_refs"`
	ArtifactRefs         []string `json:"artifact_refs"`
	ValidationRefs       []string `json:"validation_refs"`
	ErrorClass           string   `json:"error_class,omitempty"`
	TransitionReason     string   `json:"transition_reason,omitempty"`
}

type WorkflowRunResponse struct {
	ContractID        string       `json:"contract_id"`
	ContractVersion   string       `json:"contract_version"`
	WorkflowRunID     string       `json:"workflow_run_id"`
	PlanRef           string       `json:"plan_ref"`
	ProjectContextRef string       `json:"project_context_ref,omitempty"`
	TraceID           string       `json:"trace_id,omitempty"`
	Status            string       `json:"status"`
	CreatedAt         time.Time    `json:"created_at"`
	StartedAt         *time.Time   `json:"started_at,omitempty"`
	CompletedAt       *time.Time   `json:"completed_at,omitempty"`
	StepRecords       []StepRecord `json:"step_records"`
	AttemptCount      int          `json:"attempt_count"`
	QGResults         []QGResult   `json:"qg_results"`
	ApprovalRefs      []string     `json:"approval_refs"`
	EventLogRef       string       `json:"event_log_ref"`
	RecoveryRefs      []string     `json:"recovery_refs"`
	Limitations       []string     `json:"limitations"`
}

func ToWorkflowRunResponse(run *Run) WorkflowRunResponse {
	out := WorkflowRunResponse{
		ContractID:        "software-construction.WorkflowRun",
		ContractVersion:   "2.0.0",
		WorkflowRunID:     run.WorkflowRunID,
		PlanRef:           run.Plan.PlanID + "@" + run.Plan.PlanVersion,
		ProjectContextRef: run.Plan.ProjectContextRef,
		TraceID:           run.TraceID,
		Status:            run.Status,
		CreatedAt:         run.CreatedAt,
		StartedAt:         run.StartedAt,
		CompletedAt:       run.CompletedAt,
		StepRecords:       make([]StepRecord, 0, len(run.Steps)),
		AttemptCount:      0,
		QGResults:         []QGResult{},
		ApprovalRefs:      append([]string{}, run.Plan.ApprovalRefs...),
		EventLogRef:       "orchestrator-events://" + run.WorkflowRunID,
		RecoveryRefs:      []string{},
		Limitations:       append([]string{}, run.Limitations...),
	}
	// Plan order, not map iteration order, is used for deterministic output.
	for _, id := range run.Plan.WorkPackages {
		step := run.Steps[id]
		if step == nil {
			continue
		}
		out.StepRecords = append(out.StepRecords, StepRecord{
			StepID:               id,
			WorkPackageID:        id,
			OwnerSkillID:         step.WorkPackage.SkillID,
			OwnerSkillVersion:    step.WorkPackage.SkillVersion,
			Status:               contractStepStatus(step.Status),
			ExecutionState:       step.Status,
			ImplementationStatus: step.ImplementationStatus,
			VerificationStatus:   step.VerificationStatus,
			HandoffStatus:        step.HandoffStatus,
			Attempts:             step.Attempts,
			HandoffRefs:          []string{},
			ArtifactRefs:         append([]string{}, step.ArtifactRefs...),
			ValidationRefs:       append([]string{}, step.ValidationRefs...),
			ErrorClass:           step.ErrorClass,
			TransitionReason:     step.TransitionReason,
		})
		out.AttemptCount += step.Attempts
	}
	return out
}

func contractStepStatus(state string) string {
	switch state {
	case "pending", "retry_wait":
		return "pending"
	case "ready":
		return "ready"
	case "running":
		return "in_progress"
	case "succeeded":
		return "implemented"
	case "partial":
		return "partially_implemented"
	case "blocked":
		return "blocked"
	case "failed":
		return "failed"
	case "cancelled":
		return "cancelled"
	default:
		return "pending"
	}
}
