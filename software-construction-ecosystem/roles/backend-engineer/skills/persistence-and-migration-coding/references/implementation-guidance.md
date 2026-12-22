# Persistence and Migration Coding — Implementation Guidance

## Owner and source of truth
Owns repository/persistence implementation and approved migration source code only. Data Architecture designs; Platform or an authorized operator executes.

Before work, verify: DataArchitectureArtifact@1.0.0; DomainModel@1.0.0; ArchitectureDecision@1.0.0. Check authority, schema, version, applicability, evidence, and compatibility. Do not resolve conflicting upstream sources by choosing silently; capture both references and route the decision to the authoritative owner.

## Focused procedure
Implement explicit domain/storage mappings and approved transaction/index behavior; make migration code bounded and restart-safe as designed; test constraints, rollback/recovery, and compatibility in non-production; never invoke against live data.

## Verification and failure handling
No target schema or strategy is invented; migration code traces to approved design and has isolated tests; production execution is absent. Preserve baseline, fixtures, commands, exact versions, failures and exclusions. A schema-valid document is not proof of semantic correctness. Use synthetic/local data unless a specific human-approved context permits otherwise. On unsafe partial work, stop; recover only through an approved reversible step.
