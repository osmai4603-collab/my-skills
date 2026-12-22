# State and API Client Integration — Implementation Guidance

## Owner and source of truth
Owns client state and contract mapping only; API owner controls payload semantics and Backend controls server behavior.

Before work, verify: APIContractArtifact@1.0.0; ArchitectureDecision@1.0.0; SecurityControlSet@1.0.0. Check authority, schema, version, applicability, evidence, and compatibility. Do not resolve conflicting upstream sources by choosing silently; capture both references and route the decision to the authoritative owner.

## Focused procedure
Use repository-supported client conventions; separate server/view/form state; define cache freshness/invalidation; map only contract-defined errors and retryability; minimize sensitive storage/logging; test mapping, cancellation, duplicate submit, network failure and error variants.

## Verification and failure handling
No endpoint/schema/error meaning changes; sensitive values are excluded; incompatibilities route to API and Backend owners. Preserve baseline, fixtures, commands, exact versions, failures and exclusions. A schema-valid document is not proof of semantic correctness. Use synthetic/local data unless a specific human-approved context permits otherwise. On unsafe partial work, stop; recover only through an approved reversible step.
