# Audit Routing and Reporting

**Skill ID:** `software-construction.skill.audit-routing-and-reporting`
**Version:** `1.0.0` (role package version; skill lifecycle is Draft)
**Status:** Draft — NOT ASSESSED
**Primary archetype:** Orchestration / Workflow
**Standard:** Compatible with `SKL-STD-001 v1.2.0`

## Responsibility and ownership
Package and route evidence to the applicable independent QG owner; preserve source verdict/report references unchanged; produce an evidence-based construction completion report. Own coordination records `AuditReferralRegister@1.0.0` and `ConstructionCompletionReport@1.0.0`. Does not own evidence contents, evaluation criteria, findings, or verdict.

**Consumes:** accepted handoff/WorkPackage states, owner-produced validation and artifact evidence, workflow-run state, independent QG report/reference, and scope/acceptance criteria.

## Procedure
1. Determine applicable gates and required evidence from the governing integration reference and gate owner. If routing authority/source is unavailable, mark unresolved and request it.
2. Assemble only authorized, minimum necessary evidence with IDs, versions, owners, status, provenance, and access constraints. Do not alter source evidence.
3. Create a referral to the named independent gate owner with scope, criterion/evidence mapping, known limitations, and requested evaluation; submission is not a gate result.
4. Record referral lifecycle separately from returned gate status. Copy the owner's report/status and reference verbatim; if absent, state `Not Assessed`/`Not Available`.
5. Build completion report against declared WorkPackage acceptance checks and required branches. Reconcile planned versus actual scope, owner-reported outputs, validations, partial work, blockers, approvals, and next actions.
6. Keep workflow, implementation, verification, handoff, QG, release, and production-readiness states distinct. Never score or infer a QG pass.

## Acceptance and limits
Each referral has an independent owner and traceable evidence. Completion claims cite objective checks and owner evidence. Reports distinguish completed/partial/blocked/failed/cancelled work and disclose missing/stale evidence and residual uncertainty.

Use [audit independence/reporting rules](references/audit-routing-and-reporting-rules.md), [audit referral template](templates/audit-referral.md), and [completion report template](templates/construction-completion-report.md).
