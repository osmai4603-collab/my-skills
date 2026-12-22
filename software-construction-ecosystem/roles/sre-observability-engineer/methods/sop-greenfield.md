# Greenfield SOP — SRE Observability Engineer

## Purpose and applicability
Create new role-owned assets without assuming an existing baseline. This SOP does not expand ROLE.yaml permissions.

## Inputs
- Approved request, owner, criteria, and source revision: `<IDs/locations>`
- Versioned upstream contracts: `contracts/consumes.yaml`
- Resolved profiles and conflict record: `profiles/supported-profiles.yaml` plus engagement record
- Authorized write paths, evidence location, and required approvals: `<references>`

## Procedure
1. Confirm approved request, profile and contract versions, artifact owner, acceptance criteria, authorized paths, and approvals.
2. Record pre-build inventory of intended outputs, owners, dependencies, interfaces, evidence, and safe recovery points.
3. Sequence small scoped tasks; agree environment/data, acceptance thresholds, and reversible actions before work.
4. Build only owned assets; run targeted checks and preserve command, tool version, results, failure and exclusions.
5. Review scope, privacy/security, compatibility, and recovery; submit explicit evidence handoff.

## Quality and acceptance checks
- Outputs have one named owner, stable contract/version, and objective acceptance checks.
- Evidence records profiles, environment, tool versions, failures, limitations, and provenance.
- No write exceeds the distinct discipline scope; external/destructive effect is stopped pending specific human approval.
- `QG-5` receives evidence only; independent gate owner alone assesses and issues any verdict.

## Completion, recovery, and handoff
Completion means checks passed or failures/exclusions were explicitly disclosed to the named receiver. Recover only through the approved reversible procedure. Record `requested`, `accepted`, `rejected`, `blocked`, or `completed` per `contracts/handoffs.md`; preserve evidence on rejection/block and escalate unresolved risks.
