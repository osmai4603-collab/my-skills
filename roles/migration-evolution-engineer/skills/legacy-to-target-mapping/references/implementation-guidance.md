# Legacy to Target Mapping — Implementation Guidance

## Owner and source of truth
Owns source inventory and coordination register only. Data Architecture owns target data design; API Contract owns wire semantics.

Before work, verify: SystemInventory@1.0.0; DataArchitectureArtifact@1.0.0; APIContractArtifact@1.0.0; RequirementsBaseline@1.0.0. Check authority, schema, version, applicability, evidence, and compatibility. Do not resolve conflicting upstream sources by choosing silently; capture both references and route the decision to the authoritative owner.

## Focused procedure
Record system/version/owner/classification and evidence; link fields/entities to approved target decisions and source versions; mark lossy/ambiguous/privacy-sensitive mappings blocked; track compatibility windows without changing contracts; obtain specialist accept/reject handoffs.

## Verification and failure handling
No target schema, domain meaning, transformation code, or wire rule is authored; each mapping is traceable; classification gaps stop planning. Preserve baseline, fixtures, commands, exact versions, failures and exclusions. A schema-valid document is not proof of semantic correctness. Use synthetic/local data unless a specific human-approved context permits otherwise. On unsafe partial work, stop; recover only through an approved reversible step.
