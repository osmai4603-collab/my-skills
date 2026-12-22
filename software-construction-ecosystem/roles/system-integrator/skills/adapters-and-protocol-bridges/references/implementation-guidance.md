# Adapters and Protocol Bridges — Implementation Guidance

## Owner and source of truth
Owns thin boundary adapters only; internal behavior and protocol decisions remain with component/contract owners.

Before work, verify: APIContractArtifact@1.0.0; IntegrationTopology@1.0.0; SecurityControlSet@1.0.0. Check authority, schema, version, applicability, evidence, and compatibility. Do not resolve conflicting upstream sources by choosing silently; capture both references and route the decision to the authoritative owner.

## Focused procedure
Inventory protocol versions, owners, trust boundaries and approved mappings; translate at boundary while preserving errors/correlation; reject lossy/unknown mapping absent policy; minimize payload retention; test valid, invalid, optional, version-skew and unavailable cases.

## Verification and failure handling
Every mapping has an approved source; adapter does not duplicate business logic; unresolved semantics are blocked. Preserve baseline, fixtures, commands, exact versions, failures and exclusions. A schema-valid document is not proof of semantic correctness. Use synthetic/local data unless a specific human-approved context permits otherwise. On unsafe partial work, stop; recover only through an approved reversible step.
