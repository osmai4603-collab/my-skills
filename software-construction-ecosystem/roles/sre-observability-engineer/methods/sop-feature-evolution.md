# Feature evolution SOP — SRE Observability Engineer

## Purpose and applicability
Deliver a bounded incremental improvement in a running system. This SOP does not expand ROLE.yaml permissions.

## Inputs
- Approved request, owner, criteria, and source revision: `<IDs/locations>`
- Versioned upstream contracts: `contracts/consumes.yaml`
- Resolved profiles and conflict record: `profiles/supported-profiles.yaml` plus engagement record
- Authorized write paths, evidence location, and required approvals: `<references>`

## Procedure
1. Link feature intent to baseline, acceptance criteria, service constraints, release window, and profile context.
2. Slice into reversible batches; name changed outputs, preserved contracts, dependencies, owners, and measurable impact.
3. Agree feature-disable behavior, compatibility, test data, rollout/rollback condition, and recovery owner.
4. Implement only authorized assets; run contract, regression, failure-mode, and acceptance checks proportionate to risk.
5. Compare expected and observed outcomes, preserve evidence, resolve consumer response, and hand off without a gate verdict.

## Quality and acceptance checks
- Outputs have one named owner, stable contract/version, and objective acceptance checks.
- Evidence records profiles, environment, tool versions, failures, limitations, and provenance.
- No write exceeds the distinct discipline scope; external/destructive effect is stopped pending specific human approval.
- `QG-5` receives evidence only; independent gate owner alone assesses and issues any verdict.

## Completion, recovery, and handoff
Completion means checks passed or failures/exclusions were explicitly disclosed to the named receiver. Recover only through the approved reversible procedure. Record `requested`, `accepted`, `rejected`, `blocked`, or `completed` per `contracts/handoffs.md`; preserve evidence on rejection/block and escalate unresolved risks.
