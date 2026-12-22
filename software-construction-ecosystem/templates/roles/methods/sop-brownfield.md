# Brownfield SOP

## Purpose and applicability
Use this procedure to change, extend, or migrate an existing asset. Establish the current state before proposing or applying changes.

## Inputs
- Change request and approved scope: `<artifact-id@version and location>`
- Existing assets, owners, and baseline evidence: `<references>`
- Contracts, dependencies, behaviors, and profiles to preserve: `<references>`
- Authorized write scope, approvals, and acceptance criteria: `<references>`

## Procedure
1. Discover the current implementation, tests, contracts, dependencies, ownership, and relevant runtime/configuration state.
2. Capture a reproducible baseline and identify known gaps; do not treat missing evidence as proof of absence.
3. Agree and record the exact change scope, invariants, compatibility expectations, and rollback plan.
4. Add or identify failure/regression tests before changing behavior where applicable.
5. Make the smallest authorized change, preserving unrelated behavior and contracts.
6. Re-run targeted and required regression checks; compare results with the baseline.

## Quality and acceptance checks
- Discovery and baseline evidence are traceable to the affected assets and versions.
- Changed and unchanged contracts, behaviors, and owners are explicitly identified.
- No change exceeds the approved scope; failures and untested areas are disclosed.

## Completion, recovery, and handoff
- Completion criteria: `<objective checks and evidence references>`
- Recovery procedure and known-good point: `<rollback or forward-recovery steps>`
- Hand off using `contracts/handoffs.md`; retain baseline, change, and verification evidence if rejected or blocked.
- Stop and escalate undocumented ownership, destructive migration needs, incompatible contracts, or missing approvals.
