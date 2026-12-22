---
name: persistence-and-migration-coding
description: "Use when: persistence and migration coding within Backend Engineer's authorized ownership and approved upstream contracts."
---

# Persistence and Migration Coding

## Identity
- Skill ID: `software-construction.skill.persistence-and-migration-coding` · Version: `1.0.0` · Status: `Draft — NOT ASSESSED`
- Role: `software-construction.role.backend-engineer` · Archetype: `Construction / Implementation`
- Standard: `SKL-STD-001 v1.2.0`; `ROLE-PACKAGE-STANDARD-v1.0.0`

## Applicability
Use only for a bounded task with authorized scope, resolved context profiles, and upstream artifacts identified by ID/version/status.

## Non-goals
Do not change requirements, domain/data/architecture/API/UX decisions owned upstream; do not infer missing authority, approval, profile support, or successful verification. Do not perform production actions or issue QG verdicts.

## Responsibility and inputs
**Owned output:** `BackendPersistenceImplementation@1.0.0`. Owns repository/persistence implementation and approved migration source code only. Data Architecture designs; Platform or an authorized operator executes.

**Consumes:** DataArchitectureArtifact@1.0.0; DomainModel@1.0.0; ArchitectureDecision@1.0.0. Reject malformed or incompatible artifacts; missing authority/evidence/profile means `blocked`.

## Procedure
1. Establish baseline, ownership, input versions, applicable profile, and path authorization.
2. Implement explicit domain/storage mappings and approved transaction/index behavior; make migration code bounded and restart-safe as designed; test constraints, rollback/recovery, and compatibility in non-production; never invoke against live data.
3. Make the smallest reversible change in the declared role scope; preserve unrelated work and trace decisions.
4. Run bounded checks against input/output contracts and capture actual outcomes.
5. Record result, limitations, status, and handoff to the appropriate owner.

## Acceptance and evidence
- No target schema or strategy is invented; migration code traces to approved design and has isolated tests; production execution is absent.
- Record input/version provenance, scope, profile resolution, observed checks, limitations, and handoff state.
- Separate `Designed`, `Implemented`, `Tested`, and `Verified`; this skill cannot issue a QG verdict.

## Recovery and resources
Stop on ownership conflict, missing contract, unauthorized path, unsafe side effect, or absent approval. Preserve last known-good state and evidence; resume only after owner resolution.
- [Implementation guidance](references/implementation-guidance.md)
- [Work-product template](templates/work-product-template.yaml)
