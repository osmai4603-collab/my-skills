# Greenfield SOP

## Purpose and applicability
Use this procedure to create a new system, component, or other approved asset. Do not require a Brownfield inventory or assume an existing baseline.

## Inputs
- Approved brief and requirements: `<artifact-id@version and location>`
- Applicable profiles and constraints: `<profile-ids@versions>`
- Authorized write scope and owner: `<paths and role-slug>`
- Dependencies, acceptance criteria, and evidence requirements: `<references>`

## Procedure
1. Confirm approval, scope, profile resolution, ownership, and authorized write paths.
2. Record assumptions, decisions, dependencies, and a pre-build baseline of planned assets and owners.
3. Decompose work into ordered steps and small batches; identify gates, interfaces, and rollback points.
4. Build only assets owned by this role and only within its authorized write scope.
5. Validate outputs against input/output contracts and run required tests before handoff.

## Quality and acceptance checks
- Requirements and assumptions are traceable; unresolved ambiguity is escalated.
- Each output has one primary owner, a version, and required verification evidence.
- Required tests pass, and failures or exclusions are recorded without implying verification.

## Completion, recovery, and handoff
- Completion criteria: `<objective checks and evidence references>`
- On failure, preserve the last known-good state and evidence; recover using `<reversible steps>`.
- Hand off using `contracts/handoffs.md`; record `completed`, `rejected`, or `blocked` explicitly.
- Stop and escalate any out-of-scope request, missing approval, or unresolved contract conflict.
