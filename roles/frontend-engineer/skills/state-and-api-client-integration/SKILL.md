---
name: state-and-api-client-integration
description: "Use when: state and api client integration within Frontend Engineer's authorized ownership and approved upstream contracts."
---

# State and API Client Integration

## Identity
- Skill ID: `software-construction.skill.state-and-api-client-integration` · Version: `1.0.0` · Status: `Draft — NOT ASSESSED`
- Role: `software-construction.role.frontend-engineer` · Archetype: `Construction / Implementation`
- Standard: `SKL-STD-001 v1.2.0`; `ROLE-PACKAGE-STANDARD-v1.0.0`

## Applicability
Use only for a bounded task with authorized scope, resolved context profiles, and upstream artifacts identified by ID/version/status.

## Non-goals
Do not change requirements, domain/data/architecture/API/UX decisions owned upstream; do not infer missing authority, approval, profile support, or successful verification. Do not perform production actions or issue QG verdicts.

## Responsibility and inputs
**Owned output:** `FrontendApiIntegration@1.0.0`. Owns client state and contract mapping only; API owner controls payload semantics and Backend controls server behavior.

**Consumes:** APIContractArtifact@1.0.0; ArchitectureDecision@1.0.0; SecurityControlSet@1.0.0. Reject malformed or incompatible artifacts; missing authority/evidence/profile means `blocked`.

## Procedure
1. Establish baseline, ownership, input versions, applicable profile, and path authorization.
2. Use repository-supported client conventions; separate server/view/form state; define cache freshness/invalidation; map only contract-defined errors and retryability; minimize sensitive storage/logging; test mapping, cancellation, duplicate submit, network failure and error variants.
3. Make the smallest reversible change in the declared role scope; preserve unrelated work and trace decisions.
4. Run bounded checks against input/output contracts and capture actual outcomes.
5. Record result, limitations, status, and handoff to the appropriate owner.

## Acceptance and evidence
- No endpoint/schema/error meaning changes; sensitive values are excluded; incompatibilities route to API and Backend owners.
- Record input/version provenance, scope, profile resolution, observed checks, limitations, and handoff state.
- Separate `Designed`, `Implemented`, `Tested`, and `Verified`; this skill cannot issue a QG verdict.

## Recovery and resources
Stop on ownership conflict, missing contract, unauthorized path, unsafe side effect, or absent approval. Preserve last known-good state and evidence; resume only after owner resolution.
- [Implementation guidance](references/implementation-guidance.md)
- [Work-product template](templates/work-product-template.yaml)
