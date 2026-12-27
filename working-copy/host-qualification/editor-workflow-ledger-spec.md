# EditorWorkflowLedger Specification

## Mandatory fields

| Field | Purpose |
|---|---|
| `ledger_id` | Unique ledger record |
| `session_id` | Host session identifier or `UNKNOWN` |
| `host` / `host_version` | Exact editor and version |
| `agent` / `model` | Agent and exact model when available |
| `skill_id` / `skill_version` / `skill_path` | Exact invoked skill |
| `task_id` | P4/P6 task identity |
| `workspace` / `working_run_id` | Isolated execution location |
| `pre_snapshot_id` / `post_snapshot_id` | State captured around the run |
| `invocation_status` | `PASS`, `BLOCKED`, `NOT_ASSESSED`, or `UNKNOWN` |
| `application_status` | Whether the skill was applied |
| `verification_status` | Exact verification or test result |
| `raw_evidence_paths` | Raw evidence references |
| `role_deliveries` | Deliverable, owner, contract reference |
| `dependencies` | Required predecessor evidence |
| `unsupported` | Unsupported feature list |
| `resume_available` | `YES`, `NO`, or `UNKNOWN` |

## State rules

- `QUALIFIED` requires linked raw evidence and evidence within the tested scope.
- `BLOCKED` requires an explicit blocker reason and no PASS-equivalent claim.
- `NOT_ASSESSED` is used when no attempt or dimension was executed.
- Unsupported and unavailable resume paths must be distinct fields, never inferred.
