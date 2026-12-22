# Feature Evolution SOP

## Purpose and applicability
Use this procedure to add or evolve a feature within an existing system, aligning user outcomes with the verified baseline and compatibility constraints.

## Inputs
- User need, approved requirements, and measurable outcome: `<references>`
- Current feature/system baseline and supported versions: `<references>`
- Relevant contracts, owners, profiles, and dependencies: `<references>`
- Authorization, acceptance criteria, and release constraints: `<references>`

## Procedure
1. Reconcile the requested behavior with the current baseline, supported versions, and approved requirements.
2. Identify changed contracts and owners separately from contracts and owners that are only consumed.
3. Decompose the feature into small, independently verifiable batches with measurable outcomes.
4. Define compatibility, rollout, observability, and rollback requirements before implementation.
5. Implement only the authorized changes and update relevant tests and documentation.
6. Verify integration and acceptance behavior across affected boundaries and supported profiles.

## Quality and acceptance checks
- Each batch has an explicit outcome, owner, dependency, and evidence.
- Contract and ownership changes are versioned and reviewed; no silent contract changes occur.
- Integration, regression, and acceptance checks pass or their failures are reported as blockers.

## Completion, recovery, and handoff
- Completion criteria: `<objective checks and evidence references>`
- Rollback or recovery trigger and steps: `<conditions and procedure>`
- Hand off using `contracts/handoffs.md`, including evidence and any compatibility notes.
- Resolve conflicts through the owning role; stop and escalate unresolved scope, contract, or approval issues.
