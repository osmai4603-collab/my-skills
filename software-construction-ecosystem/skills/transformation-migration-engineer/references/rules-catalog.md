# Rules Catalog — transformation-migration-engineer (Candidate)

| rule_id | rule_version | requirement_type | requirement | applicability | verification_method | evidence_requirements | expected_outcome | limitations | owner_skill | profile_constraints | change_policy |
|---|---:|---|---|---|---|---|---|---|---|---|---|
| TM-01 | 1.0.0 | Normative | No migration without approved baseline and rollback plan. | all migration work | review + dry-run | baseline ref, rollback runbook | Migration cannot start unsafely | Approval may be external | transformation-migration-engineer | blocked if unresolved profile/conflict | versioned rule change |
| TM-02 | 1.0.0 | Normative | Preserve source evidence and snapshots before mutation. | any data/schema mutation | checklist/review | snapshot/export evidence | Source state recoverable | Storage/access limits may apply | transformation-migration-engineer | all | versioned rule change |
| TM-03 | 1.0.0 | Normative | Steps are idempotent/restart-safe. | all executable steps | test/review | idempotency notes/tests | Safe rerun behavior | Some external systems require compensation | transformation-migration-engineer | all | versioned rule change |
| TM-04 | 1.0.0 | Normative | Reconciliation/validation required after migration. | all | test/review | reconciliation report | Data/behavior correctness evidenced | Sampling may miss edge cases | transformation-migration-engineer | all | versioned rule change |
| TM-05 | 1.0.0 | Normative | No destructive production action without explicit approval. | prod/irreversible actions | gate/review | approval record | No unauthorized destructive action | Emergency process must be documented | transformation-migration-engineer | regulated/prod profiles | versioned rule change |
| TM-06 | 1.0.0 | Guidance | Declare compatibility/deprecation window. | contract/schema evolution | review | contract/migration plan | Consumers have transition path | Legacy consumers may be unknown | transformation-migration-engineer | brownfield/cutover | versioned rule change |
| TM-07 | 1.0.0 | Normative | Handle PII/data classification per policy. | sensitive data | review | classification + controls | No unmanaged sensitive-data handling | Legal classification may need owner | transformation-migration-engineer | regulated/sensitive | versioned rule change |
| TM-08 | 1.0.0 | Normative | Emit audit trail / ChangeSet / ValidationResult. | all | artifact check | ChangeSet + ValidationResult | Auditable execution evidence | Not a substitute for monitoring | transformation-migration-engineer | all | versioned rule change |

Status: مسودة / NOT ASSESSED. Candidate rules for DEC-003.
