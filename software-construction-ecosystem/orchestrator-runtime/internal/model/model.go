package model

import (
	"encoding/json"
	"time"
)

type Scope struct {
	InScope            []string `json:"in_scope"`
	OutOfScope         []string `json:"out_of_scope"`
	ProtectedResources []string `json:"protected_resources,omitempty"`
	AllowedOperations  []string `json:"allowed_operations"`
	BaselineRef        string   `json:"baseline_ref,omitempty"`
}

type SelectedSkill struct {
	SkillID            string `json:"skill_id"`
	SkillVersion       string `json:"skill_version"`
	SelectionRationale string `json:"selection_rationale"`
	RegistryRef        string `json:"registry_ref,omitempty"`
}

type DependencyEdge struct {
	From         string   `json:"from"` // prerequisite WorkPackage
	To           string   `json:"to"`   // dependent WorkPackage
	Type         string   `json:"type"`
	Rationale    string   `json:"rationale"`
	ArtifactRefs []string `json:"artifact_refs,omitempty"`
}

type Plan struct {
	ContractID               string           `json:"contract_id"`
	ContractVersion          string           `json:"contract_version"`
	PlanID                   string           `json:"plan_id"`
	PlanVersion              string           `json:"plan_version"`
	ProjectContextRef        string           `json:"project_context_ref"`
	RequestedOutcome         string           `json:"requested_outcome"`
	ExecutionMode            string           `json:"execution_mode"`
	ProjectMode              string           `json:"project_mode"`
	Scope                    Scope            `json:"scope"`
	SelectedSkills           []SelectedSkill  `json:"selected_skills"`
	WorkPackages             []string         `json:"work_packages"`
	DependencyEdges          []DependencyEdge `json:"dependency_edges"`
	AcceptancePolicy         []string         `json:"acceptance_policy"`
	Status                   string           `json:"status"`
	ProfileResolutionRef     string           `json:"profile_resolution_ref,omitempty"`
	SkillRegistrySnapshotRef string           `json:"skill_registry_snapshot_ref,omitempty"`
	ApprovalRefs             []string         `json:"approval_refs,omitempty"`
	QGRoutingRefs            []string         `json:"qg_routing_refs,omitempty"`
	CreatedAt                string           `json:"created_at,omitempty"`
	CreatedBy                string           `json:"created_by,omitempty"`
	Limitations              []string         `json:"limitations,omitempty"`
}

type WorkPackage struct {
	ID               string          `json:"id"`
	SkillID          string          `json:"skill_id"`
	SkillVersion     string          `json:"skill_version"`
	Payload          json.RawMessage `json:"payload"`
	Operations       []string        `json:"operations"`
	WriteSet         []string        `json:"write_set,omitempty"`
	Required         *bool           `json:"required"`
	HandoffRequired  bool            `json:"handoff_required,omitempty"`
	MaxAttempts      int             `json:"max_attempts"`
	TimeoutSeconds   int             `json:"timeout_seconds"`
	RequiresVerified bool            `json:"requires_verified,omitempty"`
}

type CreateRunRequest struct {
	Plan         Plan          `json:"plan"`
	WorkPackages []WorkPackage `json:"work_packages"`
}

type SkillConfig struct {
	SkillID          string `json:"skill_id"`
	SkillVersion     string `json:"skill_version"`
	PrimaryArchetype string `json:"primary_archetype"`
	Status           string `json:"status"`
	CapabilityStatus string `json:"capability_status"`
	Endpoint         string `json:"endpoint"`
	AuthTokenEnv     string `json:"auth_token_env,omitempty"`
	Enabled          bool   `json:"enabled"`
}

type RegistryFile struct {
	Skills []SkillConfig `json:"skills"`
}

type Step struct {
	WorkPackage          WorkPackage     `json:"work_package"`
	Status               string          `json:"status"`
	Attempts             int             `json:"attempts"`
	CreatedAt            time.Time       `json:"created_at"`
	UpdatedAt            time.Time       `json:"updated_at"`
	StartedAt            *time.Time      `json:"started_at,omitempty"`
	CompletedAt          *time.Time      `json:"completed_at,omitempty"`
	RetryAt              *time.Time      `json:"retry_at,omitempty"`
	ImplementationStatus string          `json:"implementation_status"`
	VerificationStatus   string          `json:"verification_status"`
	HandoffStatus        string          `json:"handoff_status"`
	Output               json.RawMessage `json:"output,omitempty"`
	ArtifactRefs         []string        `json:"artifact_refs,omitempty"`
	ValidationRefs       []string        `json:"validation_refs,omitempty"`
	LastError            string          `json:"last_error,omitempty"`
	ErrorClass           string          `json:"error_class,omitempty"`
	TransitionReason     string          `json:"transition_reason,omitempty"`
}

type Run struct {
	WorkflowRunID   string           `json:"workflow_run_id"`
	TraceID         string           `json:"trace_id"`
	Plan            Plan             `json:"plan"`
	Status          string           `json:"status"`
	CreatedAt       time.Time        `json:"created_at"`
	StartedAt       *time.Time       `json:"started_at,omitempty"`
	CompletedAt     *time.Time       `json:"completed_at,omitempty"`
	UpdatedAt       time.Time        `json:"updated_at"`
	CancelRequested bool             `json:"cancel_requested"`
	Steps           map[string]*Step `json:"steps"`
	Limitations     []string         `json:"limitations,omitempty"`
}

type AdapterRequest struct {
	WorkflowRunID     string          `json:"workflow_run_id"`
	TraceID           string          `json:"trace_id"`
	PlanID            string          `json:"plan_id"`
	WorkPackageID     string          `json:"work_package_id"`
	IdempotencyKey    string          `json:"idempotency_key"`
	ProjectContextRef string          `json:"project_context_ref"`
	SkillID           string          `json:"skill_id"`
	SkillVersion      string          `json:"skill_version"`
	Operations        []string        `json:"operations"`
	WriteSet          []string        `json:"write_set"`
	Payload           json.RawMessage `json:"payload"`
}

type AdapterResult struct {
	Status               string          `json:"status"` // implemented, partially_implemented, blocked, failed
	ImplementationStatus string          `json:"implementation_status,omitempty"`
	VerificationStatus   string          `json:"verification_status"`
	HandoffStatus        string          `json:"handoff_status,omitempty"`
	Output               json.RawMessage `json:"output,omitempty"`
	ArtifactRefs         []string        `json:"artifact_refs,omitempty"`
	ValidationRefs       []string        `json:"validation_refs,omitempty"`
	Error                string          `json:"error,omitempty"`
	ErrorClass           string          `json:"error_class,omitempty"`
	Retryable            bool            `json:"retryable"`
}

type Event struct {
	Sequence  uint64          `json:"sequence"`
	Timestamp time.Time       `json:"timestamp"`
	Type      string          `json:"type"`
	Actor     string          `json:"actor"`
	Reason    string          `json:"reason,omitempty"`
	RunID     string          `json:"workflow_run_id"`
	StepID    string          `json:"work_package_id,omitempty"`
	Data      json.RawMessage `json:"data,omitempty"`
	Snapshot  *Run            `json:"snapshot,omitempty"`
}
