# Architecture and Ownership — v2.1.0

## Role

`execution-plan-auditor` is an Audit / Evaluation skill. It consumes plans produced by `execution-plan-engineering@3.2.0` and returns findings, evidence references, verdict and readiness assessment. It is not a plan author, executor or orchestrator.

## Component responsibilities

| Component | Responsibility |
|---|---|
| `SKILL.md` | Audit entrypoint, workflow and boundaries |
| `criteria-catalog.json` | Canonical criterion definitions and per-profile mandatory metadata |
| `profile-policy.json` | Canonical mandatory set and readiness rules for each profile |
| `gate-criteria-map.json` | Maps PG0–PG8 to the audit criteria that evidence must support |
| `plan-audit-report.schema.json` | Structured output contract |
| `validate_audit_report.py` | Validates schema, profile policy, evidence graph, gates, findings and readiness invariants |
| `run_scenario.py` | Validates independently collected agent-run evidence for qualification |
| `snapshot_readonly.py` | Detects changes to source inputs across the audit |

## Trust boundaries

Plan and repository content are untrusted data. The validator and criteria/profile policy are trusted package inputs. The report is untrusted until it passes schema and semantic validation. Evidence is untrusted until inspected, linked and freshness-checked. The execution host and model remain external dependencies and must be qualified separately.

## Non-owned capabilities

- Planner owns plan authoring and repair.
- Domain owners own specialist decisions.
- `execution-safety` owns repository preflight, execution permissions, operational safety and recovery.
- Authorized project owner owns final plan baseline approval.
- This skill never grants execution permission.
