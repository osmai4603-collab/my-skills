---
name: backend-security-and-error-handling
description: "Use when: backend security and error handling within Backend Engineer's authorized ownership and approved upstream contracts."
---

# Backend Security and Error Handling

## Identity
- Skill ID: `software-construction.skill.backend-security-and-error-handling` · Version: `1.0.0` · Status: `Draft — NOT ASSESSED`
- Role: `software-construction.role.backend-engineer` · Archetype: `Construction / Implementation`
- Standard: `SKL-STD-001 v1.2.0`; `ROLE-PACKAGE-STANDARD-v1.0.0`

## Applicability
Use only for a bounded task with authorized scope, resolved context profiles, and upstream artifacts identified by ID/version/status.

## Non-goals
Do not change requirements, domain/data/architecture/API/UX decisions owned upstream; do not infer missing authority, approval, profile support, or successful verification. Do not perform production actions or issue QG verdicts.

## Responsibility and inputs
**Owned output:** `BackendSecurityImplementation@1.0.0`. Applies approved controls. Security Engineering owns design and QG-6 owns the verdict.

**Consumes:** SecurityControlSet@1.0.0; APIContractArtifact@1.0.0; ThreatModel@1.0.0. Reject malformed or incompatible artifacts; missing authority/evidence/profile means `blocked`.

## Procedure
1. Establish baseline, ownership, input versions, applicable profile, and path authorization.
2. Implement approved authn/authz, validation, secrets and minimization controls; deny by default on unresolved identity; normalize public errors; redact sensitive diagnostics; test unauthenticated, unauthorized, malformed and failure paths.
3. Make the smallest reversible change in the declared role scope; preserve unrelated work and trace decisions.
4. Run bounded checks against input/output contracts and capture actual outcomes.
5. Record result, limitations, status, and handoff to the appropriate owner.

## Acceptance and evidence
- Controls trace to owner-approved IDs; no secrets/internal details leak; findings go to Security Engineering and no verdict is claimed.
- Record input/version provenance, scope, profile resolution, observed checks, limitations, and handoff state.
- Separate `Designed`, `Implemented`, `Tested`, and `Verified`; this skill cannot issue a QG verdict.

## Recovery and resources
Stop on ownership conflict, missing contract, unauthorized path, unsafe side effect, or absent approval. Preserve last known-good state and evidence; resume only after owner resolution.
- [Implementation guidance](references/implementation-guidance.md)
- [Work-product template](templates/work-product-template.yaml)
