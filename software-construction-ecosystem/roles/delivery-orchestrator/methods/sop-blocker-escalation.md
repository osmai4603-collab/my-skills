# Blocker Escalation SOP

## Stop conditions
Mark the affected branch `blocked` rather than infer or proceed when scope, authority, input, ownership, profile, baseline, version, evidence, dependency, tool/skill availability, or contract conditions prevent safe coordination. Stop immediately on conflicting trusted instructions, a request to exceed authority, missing required human approval, possible evidence loss, a dependency cycle, unsafe concurrent writes, or uncertain non-idempotent outcome.

## Blocker report
Record:
- Blocker ID, timestamp, workflow/run and WorkPackage IDs, affected branch, and current separate status dimensions.
- Category, condition, evidence, and explicit impact; distinguish observed facts from assumptions.
- Scope, applicable profiles, artifact/contract IDs and versions, owners, baseline, and handoff references.
- Completed coordination steps, last known-good state, attempted checks, and partial work.
- Decision/input required, permissible options if known, and the named specialist or human authority able to resolve it.
- Retry classification, attempt bound, idempotency/baseline recheck requirements, or an explicit no-retry state.

## Escalation and retry
1. Preserve records and evidence references; do not edit or discard the disputed specialist artifact.
2. Route semantic/artifact questions to the artifact owner, priority/scope/business decisions to the authorized human, architecture conflicts to the architecture owner, security-risk decisions to the security authority, and audit questions to the independent gate owner.
3. Set the handoff/branch to `blocked`, retain the sender's coordination context, and report the next action and owner.
4. Resume only after recording an authorized resolution, any changed scope/profile/approval, and required readiness/baseline revalidation.
5. Retry only within a declared attempt bound after idempotency and side effects are reconciled; the Orchestrator never performs a specialist rollback.

## Rejection or lost context
On rejection or incomplete context, preserve the original handoff, evidence, and rationale; request the correction from its owner. Do not report acceptance, completion, verification, or a QG verdict without the corresponding source record.
