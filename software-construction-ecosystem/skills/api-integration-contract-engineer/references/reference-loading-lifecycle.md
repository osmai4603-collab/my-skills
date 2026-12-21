# Reference Loading & Lifecycle Matrix

| Reference | Purpose | Version | Load rule | Trigger | Required | Owner | Status | Fallback |
|---|---|---|---|---|---|---|---|---|
| `references/rules-catalog.md` | Skill rules and source of truth | 1.0.0 | Always | Before planning and output | Yes | software-construction.api-integration-contract-engineer | Active in draft package | Block ungrounded output |
| `references/execution-workflow.md` | Detailed execution and stop conditions | 1.0.0 | Always | Before execution | Yes | software-construction.api-integration-contract-engineer | Active in draft package | Remain read-only / blocked |
| `references/context-profiles.md` | Profile composition constraints | 1.0.0 | Conditional | Profile selection | Yes when Profiles used | software-construction.api-integration-contract-engineer | Active in draft package | `Profile Not Determined` |
| `references/ownership-boundaries.md` | In/out scope and handoffs | 1.0.0 | Always | Before ownership decisions | Yes | software-construction.api-integration-contract-engineer | Active in draft package | Do not claim ownership |
| `references/source-register.md` | Official references and revision notes | 1.0.0 | Conditional | Before external-source-derived rules | Yes when external sources used | software-construction.api-integration-contract-engineer | Registered | Mark source unavailable / rule unresolved |
| `security/threat-and-permission-model.md` | Trust boundary and permission policy | 1.0.0 | Always | Before reading/writing/tools | Yes | Skill security reviewer | Draft | Block relevant write/external action |
| `evaluations/evaluation-plan.md` | Capability evaluation | 1.0.0 | Before release decision | QA/release | Yes | Evaluation Owner | Not Run | `NOT ASSESSED` |
| `tests/acceptance-tests.md` | Defined acceptance cases | 1.0.0 | Before QA | Independent evaluation | Yes | QA Reviewer | Not Run | No approval |

## Lifecycle

Use `Registered → Active → Review Required → Superseded/Retired` as applicable. A change in an upstream standard, spec, database/framework version or policy triggers an impact review; never update rules silently. The sources in this package are registered, not certified as permanently current.
