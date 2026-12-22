# Brownfield SOP — SRE Observability Engineer

## Purpose and applicability
Change existing assets only after discovery and baseline capture. This SOP does not expand ROLE.yaml permissions.

## Inputs
- Approved request, owner, criteria, and source revision: `<IDs/locations>`
- Versioned upstream contracts: `contracts/consumes.yaml`
- Resolved profiles and conflict record: `profiles/supported-profiles.yaml` plus engagement record
- Authorized write paths, evidence location, and required approvals: `<references>`

## Procedure
1. Discover implementation, owners, tests, contracts, dependencies, relevant environment/configuration, and recent changes.
2. Capture reproducible baseline and known gaps; missing evidence is not proof of absence.
3. Record exact change scope, invariants, compatibility, impacted consumers, approval, and rollback/forward recovery.
4. Add or identify failing regression/contract checks first where applicable; change only scoped owned assets.
5. Rerun targeted/regression checks; compare baseline; confirm no silent contract or ownership change; hand off evidence.

## Quality and acceptance checks
- Outputs have one named owner, stable contract/version, and objective acceptance checks.
- Evidence records profiles, environment, tool versions, failures, limitations, and provenance.
- No write exceeds the distinct discipline scope; external/destructive effect is stopped pending specific human approval.
- `QG-5` receives evidence only; independent gate owner alone assesses and issues any verdict.

## Completion, recovery, and handoff
Completion means checks passed or failures/exclusions were explicitly disclosed to the named receiver. Recover only through the approved reversible procedure. Record `requested`, `accepted`, `rejected`, `blocked`, or `completed` per `contracts/handoffs.md`; preserve evidence on rejection/block and escalate unresolved risks.
