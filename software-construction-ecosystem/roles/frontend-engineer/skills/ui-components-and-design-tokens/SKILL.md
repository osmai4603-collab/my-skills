---
name: ui-components-and-design-tokens
description: "Use when: ui components and design tokens within Frontend Engineer's authorized ownership and approved upstream contracts."
---

# UI Components and Design Tokens

## Identity
- Skill ID: `software-construction.skill.ui-components-and-design-tokens` · Version: `1.0.0` · Status: `Draft — NOT ASSESSED`
- Role: `software-construction.role.frontend-engineer` · Archetype: `Construction / Implementation`
- Standard: `SKL-STD-001 v1.2.0`; `ROLE-PACKAGE-STANDARD-v1.0.0`

## Applicability
Use only for a bounded task with authorized scope, resolved context profiles, and upstream artifacts identified by ID/version/status.

## Non-goals
Do not change requirements, domain/data/architecture/API/UX decisions owned upstream; do not infer missing authority, approval, profile support, or successful verification. Do not perform production actions or issue QG verdicts.

## Responsibility and inputs
**Owned output:** `FrontendComponentImplementation@1.0.0`. Owns UI component realization, not design-system governance or authoritative visual decisions.

**Consumes:** DesignArtifact@1.0.0; ArchitectureDecision@1.0.0. Reject malformed or incompatible artifacts; missing authority/evidence/profile means `blocked`.

## Procedure
1. Establish baseline, ownership, input versions, applicable profile, and path authorization.
2. Resolve approved tokens, variants and interaction states; implement explicit component APIs; use semantic elements and accessible names/focus; handle validation/disabled/loading/error states; test variants and keyboard behavior.
3. Make the smallest reversible change in the declared role scope; preserve unrelated work and trace decisions.
4. Run bounded checks against input/output contracts and capture actual outcomes.
5. Record result, limitations, status, and handoff to the appropriate owner.

## Acceptance and evidence
- No unapproved token/design decision is presented as authoritative; component states match source artifact and remain presentation-focused.
- Record input/version provenance, scope, profile resolution, observed checks, limitations, and handoff state.
- Separate `Designed`, `Implemented`, `Tested`, and `Verified`; this skill cannot issue a QG verdict.

## Recovery and resources
Stop on ownership conflict, missing contract, unauthorized path, unsafe side effect, or absent approval. Preserve last known-good state and evidence; resume only after owner resolution.
- [Implementation guidance](references/implementation-guidance.md)
- [Work-product template](templates/work-product-template.yaml)
