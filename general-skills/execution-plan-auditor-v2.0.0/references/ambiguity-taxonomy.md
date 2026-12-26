# Ambiguity and Defect Taxonomy

The auditor classifies issues precisely. A vague sentence is not automatically a blocker; assess whether it permits materially different execution outcomes or prevents acceptance verification.

| Type | Description | Example pattern | Typical consequence |
|---|---|---|---|
| `GOAL_AMBIGUITY` | Desired outcome or success state is not measurable | “Improve the system” | Goal/acceptance uncertainty |
| `SCOPE_AMBIGUITY` | Included/excluded components or behavior is unclear | “Update the relevant modules” | Scope expansion or omission |
| `ACTOR_AMBIGUITY` | Responsible actor or approval authority is undefined | “The team approves” | Ownership/control gap |
| `TERM_AMBIGUITY` | Key term is undefined or overloaded | “Fast”, “secure”, “complete” | Inconsistent interpretation |
| `QUANTITY_AMBIGUITY` | Threshold, range, unit or tolerance is missing | “Support high volume” | Cannot test objectively |
| `CONDITION_AMBIGUITY` | Preconditions, branches or edge cases are missing | “Retry on failure” | Different behaviors possible |
| `SEQUENCE_AMBIGUITY` | Ordering/precedence is unclear | “Run after setup” without defining setup | Ordering defect |
| `DEPENDENCY_OMISSION` | Required dependency is absent | Consumer task precedes provider contract | Build/integration failure |
| `CONTRADICTION` | Two plan elements require incompatible outcomes | Different retention periods | Must resolve before execution |
| `UNSUPPORTED_ASSUMPTION` | Critical premise lacks evidence or owner approval | Assumes provider capability | Feasibility risk |
| `TRACEABILITY_GAP` | Source/requirement/task/criterion/evidence link is missing | In-scope requirement with no task | Coverage defect |
| `ACCEPTANCE_GAP` | Work cannot be objectively accepted | “Works as expected” | Completion ambiguity |
| `EVIDENCE_GAP` | Claimed state lacks current, relevant evidence | Gate PASS with missing file | Readiness not verified |
| `PARALLELISM_CONFLICT` | Concurrent tasks share resources/contracts/ownership without controls | Two agents edit same API/schema | Conflict/integration risk |
| `SCHEDULE_UNREALISM` | Timing, capacity, critical path or external wait unsupported | Deadline before prerequisite availability | Delivery risk |
| `RISK_UNDERSPECIFICATION` | Material risk lacks assessment/mitigation/owner | Migration risk with no rollback | Control gap |
| `CHANGE_CONTROL_GAP` | Scope or criterion change is not versioned/approved | Acceptance criteria silently weakened | Baseline integrity defect |
| `HANDOFF_MISMATCH` | Handoff identifiers/contracts differ from the authoritative plan | Task ID absent from manifest | Executor cannot safely identify scope |
| `DOMAIN_REVIEW_REQUIRED` | Specialist judgment is needed but unavailable | Accounting treatment not reviewed | Abstain / refer |

## Severity calibration

- `CRITICAL`: likely causes irreversible harm, unauthorized destructive action, severe security/data loss/compliance exposure, or invalidates the plan's core objective; hard escalation is mandatory.
- `HIGH`: blocks material execution or acceptance, creates substantial integrity/safety risk, or leaves a critical requirement unresolved.
- `MEDIUM`: creates material rework, integration, quality or schedule risk, but a controlled path remains.
- `LOW`: bounded clarity or maintainability issue with low likelihood of material execution divergence.
- `OBSERVATION`: improvement or limitation that is not a defect under the current criteria.

Severity, priority, impact, confidence and readiness are distinct dimensions. Do not calculate a single average that masks a CRITICAL/HIGH finding.
