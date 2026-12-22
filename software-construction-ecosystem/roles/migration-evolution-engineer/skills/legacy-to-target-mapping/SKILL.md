---
name: legacy-to-target-mapping
description: "Use when: legacy to target mapping within Migration Evolution Engineer's authorized ownership and approved upstream contracts."
---

# Legacy to Target Mapping

## Identity
- Skill ID: `software-construction.skill.legacy-to-target-mapping` · Version: `1.0.0` · Status: `Draft — NOT ASSESSED`
- Role: `software-construction.role.migration-evolution-engineer` · Archetype: `Transformation / Migration`
- Standard: `SKL-STD-001 v1.2.0`; `ROLE-PACKAGE-STANDARD-v1.0.0`

## Applicability
Use only for a bounded task with authorized scope, resolved context profiles, and upstream artifacts identified by ID/version/status.

## Non-goals
Do not change requirements, domain/data/architecture/API/UX decisions owned upstream; do not infer missing authority, approval, profile support, or successful verification. Do not perform production actions or issue QG verdicts.

## Responsibility and inputs
**Owned output:** `MigrationMappingRegister@1.0.0`. Owns source inventory and coordination register only. Data Architecture owns target data design; API Contract owns wire semantics.

**Consumes:** SystemInventory@1.0.0; DataArchitectureArtifact@1.0.0; APIContractArtifact@1.0.0; RequirementsBaseline@1.0.0. Reject malformed or incompatible artifacts; missing authority/evidence/profile means `blocked`.

## Procedure
1. Establish baseline, ownership, input versions, applicable profile, and path authorization.
2. Record system/version/owner/classification and evidence; link fields/entities to approved target decisions and source versions; mark lossy/ambiguous/privacy-sensitive mappings blocked; track compatibility windows without changing contracts; obtain specialist accept/reject handoffs.
3. Make the smallest reversible change in the declared role scope; preserve unrelated work and trace decisions.
4. Run bounded checks against input/output contracts and capture actual outcomes.
5. Record result, limitations, status, and handoff to the appropriate owner.

## Acceptance and evidence
- No target schema, domain meaning, transformation code, or wire rule is authored; each mapping is traceable; classification gaps stop planning.
- Record input/version provenance, scope, profile resolution, observed checks, limitations, and handoff state.
- Separate `Designed`, `Implemented`, `Tested`, and `Verified`; this skill cannot issue a QG verdict.

## Recovery and resources
Stop on ownership conflict, missing contract, unauthorized path, unsafe side effect, or absent approval. Preserve last known-good state and evidence; resume only after owner resolution.
- [Implementation guidance](references/implementation-guidance.md)
- [Work-product template](templates/work-product-template.yaml)
