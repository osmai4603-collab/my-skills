# Audit Routing and Reporting Rules

## Gate routing
Use the unchanged authoritative gate integration source to identify applicability, evidence, and independent owner. The role may package and transmit evidence within authorized boundaries, then record the report reference/status returned by that owner unchanged. Do not design the criteria, make findings, calculate verdicts, or issue any `QG-1`…`QG-7` verdict.

If a report is unavailable, status is `Not Assessed` or `Not Available`, never pass. A referral, readiness package, schema validation, or local acceptance check is not a gate evaluation.

## Completion aggregation
Completion is assessed against declared construction acceptance criteria and mandatory WorkPackages. Track implementation status separately from verification; keep handoff and workflow-run state separate; display independent QG statuses without aggregation into a score. Report completed, partial, failed, blocked, cancelled, optional pending work, unresolved decisions, evidence gaps, residual risk/uncertainty, approvals, and next action.

Do not infer release approval, production readiness, operational support, security acceptance, or QG pass from construction completion.

## Privacy and provenance
Include only evidence needed by the gate, preserve owner/source/version and timestamps, redact secrets/personal data, and obtain action-specific approval for external transfer. The gate owner controls its report and verdict lifecycle.

## Sources
Current Orchestrator `references/ownership-boundaries.md`, `references/execution-workflow.md`, and rules ORCH-08/09/16; role 1 analysis; `ROLE-PACKAGE-STANDARD-v1.0.0.md`; authoritative `QUALITY_GATES_INTEGRATION.md` at evaluation time.
