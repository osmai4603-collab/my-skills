---
name: workers-and-async-processing
description: "Use when: workers and asynchronous processing within Backend Engineer's authorized ownership and approved upstream contracts."
---

# Workers and Asynchronous Processing

## Identity
- Skill ID: `software-construction.skill.workers-and-async-processing` · Version: `1.0.0` · Status: `Draft — NOT ASSESSED`
- Role: `software-construction.role.backend-engineer` · Archetype: `Construction / Implementation`
- Standard: `SKL-STD-001 v1.2.0`; `ROLE-PACKAGE-STANDARD-v1.0.0`

## Applicability
Use only for a bounded task with authorized scope, resolved context profiles, and upstream artifacts identified by ID/version/status.

## Non-goals
Do not change requirements, domain/data/architecture/API/UX decisions owned upstream; do not infer missing authority, approval, profile support, or successful verification. Do not perform production actions or issue QG verdicts.

## Responsibility and inputs
**Owned output:** `BackendAsyncImplementation@1.0.0`. Owns worker implementation only; event semantics and cross-system composition remain elsewhere.

**Consumes:** AsyncAPIContractArtifact@1.0.0; ArchitectureDecision@1.0.0; ErrorModel@1.0.0. Reject malformed or incompatible artifacts; missing authority/evidence/profile means `blocked`.

## Procedure
1. Establish baseline, ownership, input versions, applicable profile, and path authorization.
2. Resolve delivery/order/retry assumptions from contracts; implement idempotency and correlation; bound concurrency/resources; protect logs; test duplicate, delayed, malformed, out-of-order, timeout, and unavailable-dependency cases.
3. Make the smallest reversible change in the declared role scope; preserve unrelated work and trace decisions.
4. Run bounded checks against input/output contracts and capture actual outcomes.
5. Record result, limitations, status, and handoff to the appropriate owner.

## Acceptance and evidence
- Retry and acknowledgment behavior match contract; duplicate delivery is safe; no event schema is changed.
- Record input/version provenance, scope, profile resolution, observed checks, limitations, and handoff state.
- Separate `Designed`, `Implemented`, `Tested`, and `Verified`; this skill cannot issue a QG verdict.

## Recovery and resources
Stop on ownership conflict, missing contract, unauthorized path, unsafe side effect, or absent approval. Preserve last known-good state and evidence; resume only after owner resolution.
- [Implementation guidance](references/implementation-guidance.md)
- [Work-product template](templates/work-product-template.yaml)
