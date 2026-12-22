---
name: frontend-ui-tests
description: "Use when: frontend ui tests within Frontend Engineer's authorized ownership and approved upstream contracts."
---

# Frontend UI Tests

## Identity
- Skill ID: `software-construction.skill.frontend-ui-tests` · Version: `1.0.0` · Status: `Draft — NOT ASSESSED`
- Role: `software-construction.role.frontend-engineer` · Archetype: `Construction / Implementation`
- Standard: `SKL-STD-001 v1.2.0`; `ROLE-PACKAGE-STANDARD-v1.0.0`

## Applicability
Use only for a bounded task with authorized scope, resolved context profiles, and upstream artifacts identified by ID/version/status.

## Non-goals
Do not change requirements, domain/data/architecture/API/UX decisions owned upstream; do not infer missing authority, approval, profile support, or successful verification. Do not perform production actions or issue QG verdicts.

## Responsibility and inputs
**Owned output:** `FrontendTestEvidence@1.0.0`. Owns frontend tests only; QE owns strategy and Integrator owns cross-system flow composition.

**Consumes:** FrontendAppShellImplementation@1.0.0; FrontendComponentImplementation@1.0.0; FrontendApiIntegration@1.0.0. Reject malformed or incompatible artifacts; missing authority/evidence/profile means `blocked`.

## Procedure
1. Establish baseline, ownership, input versions, applicable profile, and path authorization.
2. Select user-outcome tests with accessible selectors and deterministic fixtures; cover navigation, component states, API success/error/empty, keyboard, and responsive critical paths; record browser/profile/command/result; refer cross-service tests to Integration/QE.
3. Make the smallest reversible change in the declared role scope; preserve unrelated work and trace decisions.
4. Run bounded checks against input/output contracts and capture actual outcomes.
5. Record result, limitations, status, and handoff to the appropriate owner.

## Acceptance and evidence
- Tests are repeatable and contain no production credentials/data; assertions target user outcomes; pass is not a gate verdict.
- Record input/version provenance, scope, profile resolution, observed checks, limitations, and handoff state.
- Separate `Designed`, `Implemented`, `Tested`, and `Verified`; this skill cannot issue a QG verdict.

## Recovery and resources
Stop on ownership conflict, missing contract, unauthorized path, unsafe side effect, or absent approval. Preserve last known-good state and evidence; resume only after owner resolution.
- [Implementation guidance](references/implementation-guidance.md)
- [Work-product template](templates/work-product-template.yaml)
