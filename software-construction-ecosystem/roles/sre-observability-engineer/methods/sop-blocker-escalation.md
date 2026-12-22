# Blocker escalation SOP — SRE Observability Engineer

## Purpose and applicability
Stop safely when scope, authority, evidence, policy, or contract conditions are unmet. This SOP does not expand ROLE.yaml permissions.

## Inputs
- Approved request, owner, criteria, and source revision: `<IDs/locations>`
- Versioned upstream contracts: `contracts/consumes.yaml`
- Resolved profiles and conflict record: `profiles/supported-profiles.yaml` plus engagement record
- Authorized write paths, evidence location, and required approvals: `<references>`

## Procedure
1. Set BLOCKED for missing approval, unresolved profile/contract conflict, unknown owner, unauthorized path, unsafe data handling, or critical non-reproducible evidence.
2. Preserve last known-good state; do not guess, bypass controls, hide failures, or broaden write scope.
3. Record blocker ID, affected revision, condition, evidence, impact, safe checks attempted, decision needed, and decision owner.
4. Route technical contract issue to artifact owner; production/risk/waiver/policy exception to the authorized human and independent gate owner.
5. Resume only after documented disposition and scope/profile revalidation; retain rejected/blocked context and retry conditions.

## Quality and acceptance checks
- Outputs have one named owner, stable contract/version, and objective acceptance checks.
- Evidence records profiles, environment, tool versions, failures, limitations, and provenance.
- No write exceeds the distinct discipline scope; external/destructive effect is stopped pending specific human approval.
- `QG-5` receives evidence only; independent gate owner alone assesses and issues any verdict.

## Completion, recovery, and handoff
Completion means checks passed or failures/exclusions were explicitly disclosed to the named receiver. Recover only through the approved reversible procedure. Record `requested`, `accepted`, `rejected`, `blocked`, or `completed` per `contracts/handoffs.md`; preserve evidence on rejection/block and escalate unresolved risks.
