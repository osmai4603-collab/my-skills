# Brownfield Refactoring and Strangler Patterns — Implementation Guidance

## Owner and source of truth
Owns transition sequencing, compatibility window and handoff only; not architecture or specialist refactoring.

Before work, verify: SystemInventory@1.0.0; ArchitectureDecision@1.0.0; APIContractArtifact@1.0.0; RequirementsBaseline@1.0.0. Check authority, schema, version, applicability, evidence, and compatibility. Do not resolve conflicting upstream sources by choosing silently; capture both references and route the decision to the authoritative owner.

## Focused procedure
Capture actual baseline/dependencies/owners/versions; sequence bounded transition slices only from approved architecture; route decomposition/data/API/security/operations decisions to owners; define checkpoints/recovery dependencies; keep implementation and Platform release outside role.

## Verification and failure handling
Topology is approved; each work package has specialist owner/interface/evidence; coordination plan is not represented as executed migration. Preserve baseline, fixtures, commands, exact versions, failures and exclusions. A schema-valid document is not proof of semantic correctness. Use synthetic/local data unless a specific human-approved context permits otherwise. On unsafe partial work, stop; recover only through an approved reversible step.
