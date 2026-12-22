# Reference Loading & Lifecycle Matrix

| Reference | Purpose | Version | Load rule | Trigger | Required | Owner | Status | Fallback |
|---|---|---:|---|---|---|---|---|---|
| `references/ownership-boundaries.md` | Domain ownership and handoff | 1.0.0 | Always | Scoping and referral | Yes | system-requirements-engineer | Draft / active in package | Do not claim ambiguous ownership |
| `references/rules-catalog.md` | Rule source of truth | 1.1.0 | Always | Analysis and output | Yes | system-requirements-engineer | Draft | Block unsupported quality claims |
| `references/domain-model.md` | Concepts and taxonomy | 1.0.0 | Always | Before analysis | Yes | system-requirements-engineer | Draft | Use explicit unknowns |
| `references/workflow-details.md` | Elicitation methods | 1.0.0 | Always | Discovery planning | Yes | system-requirements-engineer | Draft | Record method limitation |
| `references/execution-workflow.md` | Full workflow and stop conditions | 1.0.0 | Always | Before execution | Yes | system-requirements-engineer | Draft | Stop affected activity |
| `references/evidence-standard.md` | Evidence and quality verification | 1.0.0 | Always | Evidence collection / baseline | Yes | system-requirements-engineer | Draft | Keep claim unverified |
| `references/prioritization-model.md` | Priority decision support | 1.0.0 | Conditional | Setting/changing priority | Yes when used | system-requirements-engineer | Draft | Leave priority proposed |
| `references/context-profiles.md` + `profiles/*.json` | Profile registry | 1.0.0 | Conditional | Context selection | Yes when used | system-requirements-engineer | مسودة / NOT ASSESSED | Profile Not Determined |
| `references/change-management.md` | Baseline evolution | 1.0.0 | Conditional | Brownfield / change | Yes when used | system-requirements-engineer | Draft | Preserve prior baseline |
| `references/source-register.md` | Authority/source metadata | 1.0.0 | Conditional | External/package source used | Yes when used | skill maintainer | Registered | Mark source unavailable |
| `security/threat-and-permission-model.md` | Trust and permission boundaries | 1.0.0 | Always | Before data/tools | Yes | security reviewer | مسودة / NOT ASSESSED | Read-only or blocked |
| `references/operational-signals.md` | Runtime and audit fields | 1.0.0 | Conditional | Orchestrated execution | Yes when integrated | runtime owner | Draft | Manual correlation record |
| `templates/output-template.md` | Baseline authoring | 1.0.0 | Before handoff | Baseline output | Yes | system-requirements-engineer | Draft | Do not omit mandatory registers |
| `tests/acceptance-scenarios.md` | Acceptance coverage | 1.1.0 | Before QA | Regression / release | Yes | QA owner | Authored / NOT RUN | No release approval |
| `evaluations/evaluation-plan.md` | Capability assessment | 1.0.0 | Before release decision | G4 | Yes | evaluation owner | NOT ASSESSED | Keep disabled |

## Lifecycle

Use `Registered → Active → Review Required → Superseded / Retired` as applicable. For each important reference, record owner, authority, version/date, scope, linked rules/Profiles, review trigger and last review. A revised source triggers impact analysis; never silently rewrite a rule or a historical decision. Current registered sources are not certified as permanently current.
