---
name: brownfield-refactoring-and-strangler-patterns
description: "Use when: brownfield refactoring and strangler patterns within Migration Evolution Engineer's authorized ownership and approved upstream contracts."
---

# Brownfield Refactoring and Strangler Patterns

## Identity
- Skill ID: `software-construction.skill.brownfield-refactoring-and-strangler-patterns` · Version: `1.0.0` · Status: `Draft — NOT ASSESSED`
- Role: `software-construction.role.migration-evolution-engineer` · Archetype: `Transformation / Migration`
- Standard: `SKL-STD-001 v1.2.0`; `ROLE-PACKAGE-STANDARD-v1.0.0`

## Applicability
Use only for a bounded task with authorized scope, resolved context profiles, and upstream artifacts identified by ID/version/status.

## Non-goals
Do not change requirements, domain/data/architecture/API/UX decisions owned upstream; do not infer missing authority, approval, profile support, or successful verification. Do not perform production actions or issue QG verdicts.

## Responsibility and inputs
**Owned output:** `BrownfieldEvolutionCoordinationPlan@1.0.0`. Owns transition sequencing, compatibility window and handoff only; not architecture or specialist refactoring.

**Consumes:** SystemInventory@1.0.0; ArchitectureDecision@1.0.0; APIContractArtifact@1.0.0; RequirementsBaseline@1.0.0. Reject malformed or incompatible artifacts; missing authority/evidence/profile means `blocked`.

## Procedure
1. Establish baseline, ownership, input versions, applicable profile, and path authorization.
2. Capture actual baseline/dependencies/owners/versions; sequence bounded transition slices only from approved architecture; route decomposition/data/API/security/operations decisions to owners; define checkpoints/recovery dependencies; keep implementation and Platform release outside role.
3. Make the smallest reversible change in the declared role scope; preserve unrelated work and trace decisions.
4. Run bounded checks against input/output contracts and capture actual outcomes.
5. Record result, limitations, status, and handoff to the appropriate owner.

## Acceptance and evidence
- Topology is approved; each work package has specialist owner/interface/evidence; coordination plan is not represented as executed migration.
- Record input/version provenance, scope, profile resolution, observed checks, limitations, and handoff state.
- Separate `Designed`, `Implemented`, `Tested`, and `Verified`; this skill cannot issue a QG verdict.

## Recovery and resources
Stop on ownership conflict, missing contract, unauthorized path, unsafe side effect, or absent approval. Preserve last known-good state and evidence; resume only after owner resolution.
- [Implementation guidance](references/implementation-guidance.md)
- [Work-product template](templates/work-product-template.yaml)
