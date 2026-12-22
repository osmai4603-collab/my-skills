---
name: app-shell-and-routing
description: "Use when: app shell and routing within Frontend Engineer's authorized ownership and approved upstream contracts."
---

# App Shell and Routing

## Identity
- Skill ID: `software-construction.skill.app-shell-and-routing` · Version: `1.0.0` · Status: `Draft — NOT ASSESSED`
- Role: `software-construction.role.frontend-engineer` · Archetype: `Construction / Implementation`
- Standard: `SKL-STD-001 v1.2.0`; `ROLE-PACKAGE-STANDARD-v1.0.0`

## Applicability
Use only for a bounded task with authorized scope, resolved context profiles, and upstream artifacts identified by ID/version/status.

## Non-goals
Do not change requirements, domain/data/architecture/API/UX decisions owned upstream; do not infer missing authority, approval, profile support, or successful verification. Do not perform production actions or issue QG verdicts.

## Responsibility and inputs
**Owned output:** `FrontendAppShellImplementation@1.0.0`. Owns shell/navigation implementation; UX owns journey decisions and Architecture owns boundaries.

**Consumes:** DesignArtifact@1.0.0; ArchitectureDecision@1.0.0; Requirement@2.0.0. Reject malformed or incompatible artifacts; missing authority/evidence/profile means `blocked`.

## Procedure
1. Establish baseline, ownership, input versions, applicable profile, and path authorization.
2. Inventory entry points and route conventions; implement only approved journey structure; define loading, empty, denied, not-found and recovery states; use route guards only as usability controls; test deep links, refresh, history and keyboard navigation.
3. Make the smallest reversible change in the declared role scope; preserve unrelated work and trace decisions.
4. Run bounded checks against input/output contracts and capture actual outcomes.
5. Record result, limitations, status, and handoff to the appropriate owner.

## Acceptance and evidence
- Routes trace to journeys/requirements; unknown and denied paths fail safely; no API or backend authorization is invented.
- Record input/version provenance, scope, profile resolution, observed checks, limitations, and handoff state.
- Separate `Designed`, `Implemented`, `Tested`, and `Verified`; this skill cannot issue a QG verdict.

## Recovery and resources
Stop on ownership conflict, missing contract, unauthorized path, unsafe side effect, or absent approval. Preserve last known-good state and evidence; resume only after owner resolution.
- [Implementation guidance](references/implementation-guidance.md)
- [Work-product template](templates/work-product-template.yaml)
