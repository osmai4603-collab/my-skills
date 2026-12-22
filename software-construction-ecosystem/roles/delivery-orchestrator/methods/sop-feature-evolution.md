# Feature Evolution SOP

## Purpose and applicability
Use to coordinate a feature or capability increment in an existing system. This procedure adapts the approved role-package Feature Evolution method template and leaves product decisions and feature implementation with their designated owners.

## Inputs
- User need, authorized outcome, product priority, and measurable acceptance criteria: `<references>`
- Current feature/system baseline and supported versions: `<references>`
- Requirements, design, API/data, UX, implementation, and test ownership references: `<references>`
- Applicable profiles, dependencies, approvals, and release constraints: `<references>`

## Procedure
1. Reconcile the requested increment with the existing baseline, approved requirement/brief, supported versions, and explicit product decisions.
2. Ask each relevant specialist owner to identify changed contracts/artifacts separately from consumed-but-unchanged ones.
3. Decompose the increment into small, independently owned WorkPackages with measurable outcomes, dependencies, acceptance evidence, and rollback/recovery ownership.
4. Model hard, soft, and synchronization dependencies; resolve cycles and incompatible versions before scheduling.
5. Specify contract/version pins, integration points, rollout/observability needs, and reversible boundaries as coordination constraints, not specialist designs.
6. Dispatch a safe topological wave only when inputs are ready, receiver acceptance is explicit, WIP permits, and no shared write/resource conflict remains.
7. At integration points, reconcile contract refs, evidence, scope changes, and implementation/verification states; escalate disputed semantics to the primary owner.

## Quality and acceptance checks
- Each batch has a distinct owner, outcome, dependency rationale, and evidence-based acceptance check.
- Changed owners/contracts and unchanged dependencies are explicit; no silent contract or scope mutation occurs.
- Integration, regression, and acceptance evidence is linked to its producing owner; unverified work is never reported verified.
- Risks, rejected handoffs, blocked branches, and release approvals remain separately visible.

## Completion, recovery, and handoff
- Completion criteria: `<increment acceptance checks and evidence references>`
- Recovery owner, trigger, and path: `<references>`
- Use `../contracts/handoffs.md` for transfers and preserve version/compatibility notes.
- Stop and escalate unresolved product scope, ownership, contract, profile, or approval conflicts.
