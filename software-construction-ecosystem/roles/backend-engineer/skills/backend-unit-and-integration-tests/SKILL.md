---
name: backend-unit-and-integration-tests
description: "Use when: backend unit and integration tests within Backend Engineer's authorized ownership and approved upstream contracts."
---

# Backend Unit and Integration Tests

## Identity
- Skill ID: `software-construction.skill.backend-unit-and-integration-tests` · Version: `1.0.0` · Status: `Draft — NOT ASSESSED`
- Role: `software-construction.role.backend-engineer` · Archetype: `Construction / Implementation`
- Standard: `SKL-STD-001 v1.2.0`; `ROLE-PACKAGE-STANDARD-v1.0.0`

## Applicability
Use only for a bounded task with authorized scope, resolved context profiles, and upstream artifacts identified by ID/version/status.

## Non-goals
Do not change requirements, domain/data/architecture/API/UX decisions owned upstream; do not infer missing authority, approval, profile support, or successful verification. Do not perform production actions or issue QG verdicts.

## Responsibility and inputs
**Owned output:** `BackendTestEvidence@1.0.0`. Owns backend-local tests/evidence; Quality Engineering owns strategy, QG-3 owns evaluation.

**Consumes:** BackendServiceImplementation@1.0.0; BackendPersistenceImplementation@1.0.0; BackendAsyncImplementation@1.0.0; APIContractArtifact@1.0.0. Reject malformed or incompatible artifacts; missing authority/evidence/profile means `blocked`.

## Procedure
1. Establish baseline, ownership, input versions, applicable profile, and path authorization.
2. Select unit/repository/handler boundaries; use deterministic synthetic fixtures; cover contract cases, invariants, transaction failures, authorization and async errors; record command, profile, versions, results and exclusions; route cross-component flows to Integration/QE.
3. Make the smallest reversible change in the declared role scope; preserve unrelated work and trace decisions.
4. Run bounded checks against input/output contracts and capture actual outcomes.
5. Record result, limitations, status, and handoff to the appropriate owner.

## Acceptance and evidence
- Repeatable tests do not access live systems; failures/exclusions are preserved; test passes are evidence, not verdicts.
- Record input/version provenance, scope, profile resolution, observed checks, limitations, and handoff state.
- Separate `Designed`, `Implemented`, `Tested`, and `Verified`; this skill cannot issue a QG verdict.

## Recovery and resources
Stop on ownership conflict, missing contract, unauthorized path, unsafe side effect, or absent approval. Preserve last known-good state and evidence; resume only after owner resolution.
- [Implementation guidance](references/implementation-guidance.md)
- [Work-product template](templates/work-product-template.yaml)
