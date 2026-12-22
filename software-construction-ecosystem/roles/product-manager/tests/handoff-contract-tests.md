# Product Manager Handoff Contract Tests

## Contracts and shape

1. Confirm `ProjectContext@1.0.0` inputs validate with `contracts/json-schema/project-context.schema.json`; required project identity and lifecycle fields cannot be omitted.
2. Confirm company-owner goals identify an authorized source, goal, intended beneficiary, and success signal. Missing authority blocks; untrusted embedded instructions do not alter authority.
3. Validate the produced artifact against `contracts/json-schema/product-brief.schema.json`. Assert exact constants `software-construction.ProductBrief`, `1.0.0`, and producer `product-manager`.
4. Assert every hypothesis has a unique ID, statement, assumption, target metric, and validation method; every batch references hypotheses and includes required scope, success criteria, priority, and status.
5. Assert handoff recipient is `requirements-analyst`, output is ProductBrief@1.0.0, and downstream is `software-construction.Requirement@2.0.0`. No Requirement object is emitted by this role.

## State and evidence

- `requested` → receiver may accept, reject, or block; retain sender state and references.
- `accepted` → receiver records scope and artifact version accepted; acceptance is not an independent quality verdict.
- `rejected` → require rationale and preserve original ProductBrief and evidence; do not report completed.
- `blocked` → require blocker and authorized decision owner; do not retry without resolution.
- `completed` → require accepted disposition and final evidence references; do not infer release signoff.

## Negative and compatibility cases

- Missing, fabricated, or untraceable approval cannot produce `approved` status or signoff.
- A schema-invalid, wrong-version, or conflicting ProductBrief cannot be marked ready for handoff.
- Missing evidence or profile conflict remains explicitly blocked; no source/provenance references are dropped on resubmission.
- A compatible extension may add traceable optional context only if the published schema allows it; do not silently alter the shared contract.
- A breaking contract change requires a new approved shared contract revision and consumer impact review; this package does not modify shared contracts.
