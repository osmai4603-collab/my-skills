# Service and Handler Implementation — Implementation Guidance

## Owner and source of truth
Owns transport handlers and application use cases only; API semantics and domain meaning remain with their owners.

Before work, verify: APIContractArtifact@1.0.0; DomainModel@1.0.0; ArchitectureDecision@1.0.0. Check authority, schema, version, applicability, evidence, and compatibility. Do not resolve conflicting upstream sources by choosing silently; capture both references and route the decision to the authoritative owner.

## Focused procedure
Map each approved operation to a handler and use case; validate boundary inputs, preserve domain invariants, translate expected failures to contract-defined responses, and test success/denial/error paths.

## Verification and failure handling
Trace every handler to a contract operation/version; do not infer endpoints or business rules; confirm safe error mapping. Preserve baseline, fixtures, commands, exact versions, failures and exclusions. A schema-valid document is not proof of semantic correctness. Use synthetic/local data unless a specific human-approved context permits otherwise. On unsafe partial work, stop; recover only through an approved reversible step.
