---
name: service-and-handler-implementation
description: "Use when: service and handler implementation within Backend Engineer's authorized ownership and approved upstream contracts."
---

# Service and Handler Implementation

## Identity
- Skill ID: `software-construction.skill.service-and-handler-implementation` · Version: `1.0.0` · Status: `Draft — NOT ASSESSED`
- Role: `software-construction.role.backend-engineer` · Archetype: `Construction / Implementation`
- Standard: `SKL-STD-001 v1.2.0`; `ROLE-PACKAGE-STANDARD-v1.0.0`

## Applicability
Use only for a bounded task with authorized scope, resolved context profiles, and upstream artifacts identified by ID/version/status.

## Non-goals
Do not change requirements, domain/data/architecture/API/UX decisions owned upstream; do not infer missing authority, approval, profile support, or successful verification. Do not perform production actions or issue QG verdicts.

## Responsibility and inputs
**Owned output:** `BackendServiceImplementation@1.0.0`. Owns transport handlers and application use cases only; API semantics and domain meaning remain with their owners.

**Consumes:** APIContractArtifact@1.0.0; DomainModel@1.0.0; ArchitectureDecision@1.0.0. Reject malformed or incompatible artifacts; missing authority/evidence/profile means `blocked`.

## Procedure
1. Establish baseline, ownership, input versions, applicable profile, and path authorization.
2. Map each approved operation to a handler and use case; validate boundary inputs, preserve domain invariants, translate expected failures to contract-defined responses, and test success/denial/error paths.
3. Make the smallest reversible change in the declared role scope; preserve unrelated work and trace decisions.
4. Run bounded checks against input/output contracts and capture actual outcomes.
5. Record result, limitations, status, and handoff to the appropriate owner.

## Acceptance and evidence
- Trace every handler to a contract operation/version; do not infer endpoints or business rules; confirm safe error mapping.
- Record input/version provenance, scope, profile resolution, observed checks, limitations, and handoff state.
- Separate `Designed`, `Implemented`, `Tested`, and `Verified`; this skill cannot issue a QG verdict.

## Recovery and resources
Stop on ownership conflict, missing contract, unauthorized path, unsafe side effect, or absent approval. Preserve last known-good state and evidence; resume only after owner resolution.
- [Implementation guidance](references/implementation-guidance.md)
- [Work-product template](templates/work-product-template.yaml)
