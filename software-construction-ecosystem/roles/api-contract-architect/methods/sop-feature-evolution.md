# Feature Evolution SOP — API Contract Architect

## Purpose and inputs
Use to design a feature within an existing system. Inputs: measurable approved user outcome, current baseline and supported versions, affected requirements / profiles, contract owners, release constraints, and acceptance criteria.

## Procedure
1. Reconcile the feature request with the verified baseline, ownership map, and existing compatibility promises.
2. Identify new, changed, and unchanged artifacts and owners; separate requirements, semantics, system-level decisions, persistence, and wire contracts.
3. Decompose decisions into small, independently reviewable increments with dependencies and observable acceptance criteria.
4. Specify compatibility, rollout, observability, and rollback needs for the implementation owner; do not enact them.
5. Update the role-owned design only, validate consistency across boundaries, and capture approvals and evidence.

## Quality, recovery, and handoff
Acceptance requires traceability to the approved outcome, explicit compatibility impact and consumer owners, no silent contract changes, and a reversible implementation handoff. If a dependency or breaking change is unresolved, stop and escalate. Transfer using `contracts/handoffs.md` with evidence and recovery conditions.
