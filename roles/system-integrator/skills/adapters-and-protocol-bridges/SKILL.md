---
name: adapters-and-protocol-bridges
description: "Use when: adapters and protocol bridges within System Integrator's authorized ownership and approved upstream contracts."
---

# Adapters and Protocol Bridges

## Identity
- Skill ID: `software-construction.skill.adapters-and-protocol-bridges` · Version: `1.0.0` · Status: `Draft — NOT ASSESSED`
- Role: `software-construction.role.system-integrator` · Archetype: `Construction / Implementation`
- Standard: `SKL-STD-001 v1.2.0`; `ROLE-PACKAGE-STANDARD-v1.0.0`

## Applicability
Use only for a bounded task with authorized scope, resolved context profiles, and upstream artifacts identified by ID/version/status.

## Non-goals
Do not change requirements, domain/data/architecture/API/UX decisions owned upstream; do not infer missing authority, approval, profile support, or successful verification. Do not perform production actions or issue QG verdicts.

## Responsibility and inputs
**Owned output:** `IntegrationAdapterImplementation@1.0.0`. Owns thin boundary adapters only; internal behavior and protocol decisions remain with component/contract owners.

**Consumes:** APIContractArtifact@1.0.0; IntegrationTopology@1.0.0; SecurityControlSet@1.0.0. Reject malformed or incompatible artifacts; missing authority/evidence/profile means `blocked`.

## Procedure
1. Establish baseline, ownership, input versions, applicable profile, and path authorization.
2. Inventory protocol versions, owners, trust boundaries and approved mappings; translate at boundary while preserving errors/correlation; reject lossy/unknown mapping absent policy; minimize payload retention; test valid, invalid, optional, version-skew and unavailable cases.
3. Make the smallest reversible change in the declared role scope; preserve unrelated work and trace decisions.
4. Run bounded checks against input/output contracts and capture actual outcomes.
5. Record result, limitations, status, and handoff to the appropriate owner.

## Acceptance and evidence
- Every mapping has an approved source; adapter does not duplicate business logic; unresolved semantics are blocked.
- Record input/version provenance, scope, profile resolution, observed checks, limitations, and handoff state.
- Separate `Designed`, `Implemented`, `Tested`, and `Verified`; this skill cannot issue a QG verdict.

## Recovery and resources
Stop on ownership conflict, missing contract, unauthorized path, unsafe side effect, or absent approval. Preserve last known-good state and evidence; resume only after owner resolution.
- [Implementation guidance](references/implementation-guidance.md)
- [Work-product template](templates/work-product-template.yaml)
