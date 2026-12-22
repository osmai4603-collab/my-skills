---
name: integration-verification
description: "Use when: integration verification within System Integrator's authorized ownership and approved upstream contracts."
---

# Integration Verification

## Identity
- Skill ID: `software-construction.skill.integration-verification` · Version: `1.0.0` · Status: `Draft — NOT ASSESSED`
- Role: `software-construction.role.system-integrator` · Archetype: `Construction / Implementation`
- Standard: `SKL-STD-001 v1.2.0`; `ROLE-PACKAGE-STANDARD-v1.0.0`

## Applicability
Use only for a bounded task with authorized scope, resolved context profiles, and upstream artifacts identified by ID/version/status.

## Non-goals
Do not change requirements, domain/data/architecture/API/UX decisions owned upstream; do not infer missing authority, approval, profile support, or successful verification. Do not perform production actions or issue QG verdicts.

## Responsibility and inputs
**Owned output:** `IntegrationVerificationEvidence@1.0.0`. Owns integration scenario implementation/evidence; QE defines strategy and audit gates retain verdicts.

**Consumes:** BackendImplementation@1.0.0; FrontendImplementation@1.0.0; APIContractArtifact@1.0.0; IntegrationTopology@1.0.0. Reject malformed or incompatible artifacts; missing authority/evidence/profile means `blocked`.

## Procedure
1. Establish baseline, ownership, input versions, applicable profile, and path authorization.
2. Trace scenarios to requirements and contract versions; isolate local/mocked/approved environment; exercise compatibility, sequencing, timeout, retry, partial failure and recovery; record setup/commands/results/limits; route defect to component owner without editing its internals.
3. Make the smallest reversible change in the declared role scope; preserve unrelated work and trace decisions.
4. Run bounded checks against input/output contracts and capture actual outcomes.
5. Record result, limitations, status, and handoff to the appropriate owner.

## Acceptance and evidence
- Results are reproducible or exploratory-labeled; versions/environment are exact; evidence is not a QG verdict.
- Record input/version provenance, scope, profile resolution, observed checks, limitations, and handoff state.
- Separate `Designed`, `Implemented`, `Tested`, and `Verified`; this skill cannot issue a QG verdict.

## Recovery and resources
Stop on ownership conflict, missing contract, unauthorized path, unsafe side effect, or absent approval. Preserve last known-good state and evidence; resume only after owner resolution.
- [Implementation guidance](references/implementation-guidance.md)
- [Work-product template](templates/work-product-template.yaml)
