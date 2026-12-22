# Handoff and Dependency Control

**Skill ID:** `software-construction.skill.handoff-and-dependency-control`
**Version:** `1.0.0` (role package version; skill lifecycle is Draft)
**Status:** Draft — NOT ASSESSED
**Primary archetype:** Orchestration / Workflow
**Standard:** Compatible with `SKL-STD-001 v1.2.0`

## Responsibility and ownership
Maintain explicit handoff records and dependency readiness from plan through receiver disposition. Own only `HandoffRegister@1.0.0`; do not own the transferred specialist artifacts, decide their semantic acceptance, or override the receiving owner's response.

**Consumes:** versioned `WorkflowPlan@1.0.0`/`WorkPackage@1.0.0`, shared `Handoff@1.0.0`, owner-produced `ValidationResult@1.0.0` and `ChangeSet@1.1.0`, artifact inventory, and receiver responses.

## Procedure
1. Before dispatch, verify sender/receiver, authorized scope, required inputs, contract/version, freshness/status, acceptance criteria, evidence, profile, approvals, and dependencies.
2. Create a handoff record with unique ID, reason, explicit requested outcome, artifact versions/owners, evidence provenance, constraints, decision owner, and next action.
3. Set `requested` only after a complete transfer is recorded. Send to the trusted receiver; never treat dispatch, silence, or timeout as acceptance.
4. Record the receiver's explicit `accepted`, `rejected`, `blocked`, or `completed` response with actor, timestamp, and rationale. Keep the sender's record and preserve revision history.
5. On rejection, return the defect to the proper owner without losing original context. On block, hold dependent work and escalate to an authorized decision owner.
6. Reconcile upstream version changes, stale evidence, cycles, baseline drift, and partial failure before any retry or downstream readiness decision.
7. Track workflow, handoff, artifact, implementation, verification, and QG states independently. Completed handoff does not imply verification or gate pass.

## Acceptance and evidence
Every handoff has explicit current state, contract/version and owner, evidence refs, scope/profile, receiver rationale, and next action. Retries are bounded and idempotency-aware; uncertain side effects require reconciliation, not automatic retry.

Read [handoff lifecycle](references/handoff-lifecycle.md) and use [handoff register template](templates/handoff-register.md). Gate authority and specialist acceptance remain external.
