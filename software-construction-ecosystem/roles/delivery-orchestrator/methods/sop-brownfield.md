# Brownfield SOP

## Purpose and applicability
Use when coordinating changes to an existing product, repository, or service. This procedure adapts the approved role-package Brownfield method template. The executor owns the actual workspace baseline and ChangeSet; the Delivery Orchestrator records and checks references only.

## Inputs
- Authorized change request, intended outcome, and approved scope: `<references>`
- Executor-owned baseline and protected/dirty-path inventory: `<references>`
- Existing artifacts, owners, contracts, compatibility constraints, and open defects: `<references>`
- Applicable product/environment/assurance profiles and approval policy: `<references>`
- Acceptance checks, evidence expectations, and rollback owner: `<references>`

## Procedure
1. Confirm the request concerns an existing system and require the executing owner to identify repository identity, baseline timestamp/revision, dirty state, and protected paths before any mutation.
2. Record the authoritative current artifacts, owners, versions, statuses, consumers, and what is not inspected or verified.
3. Separate intended changes from invariants and protected assets. Route ownership or semantic questions to their specialist owner.
4. Resolve profile and contract compatibility; identify stale inputs, baseline drift, and missing regression evidence as explicit blockers.
5. Derive the DAG and bounded WorkPackages from contracts and decision prerequisites. Record sequencing, synchronization points, WIP limits, conflict checks, and recovery owners.
6. Require the executor to capture any applicable failure/regression tests before behavior changes and to own all workspace mutation and ChangeSet evidence.
7. Re-check baseline freshness and readiness before dispatch and at synchronization points. Pause the affected branch on drift or unclassified changes.

## Quality and acceptance checks
- Baseline is reproducible and linked to the correct repository/assets; unknown areas are called out.
- Required unchanged contracts, behaviors, owners, protected paths, and compatibility expectations are explicit.
- No workspace write is attributed to this coordination role; executor-owned ChangeSets remain authoritative.
- Implementation and verification are distinct; failure, partial work, and untested areas are disclosed.

## Completion, recovery, and handoff
- Completion criteria: `<change-plan checks and evidence references>`
- Recovery owner and known-good baseline: `<specialist role and references>`
- Use `../contracts/handoffs.md`; preserve baseline, ChangeSet, validation, and rejection/blocker references.
- Stop on stale baseline, unexplained drift, undocumented ownership, destructive migration, incompatible contract, or missing approval. The Orchestrator does not roll back specialist changes.
