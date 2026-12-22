---
name: responsive-and-a11y-implementation
description: "Use when: responsive and accessibility implementation within Frontend Engineer's authorized ownership and approved upstream contracts."
---

# Responsive and Accessibility Implementation

## Identity
- Skill ID: `software-construction.skill.responsive-and-a11y-implementation` · Version: `1.0.0` · Status: `Draft — NOT ASSESSED`
- Role: `software-construction.role.frontend-engineer` · Archetype: `Construction / Implementation`
- Standard: `SKL-STD-001 v1.2.0`; `ROLE-PACKAGE-STANDARD-v1.0.0`

## Applicability
Use only for a bounded task with authorized scope, resolved context profiles, and upstream artifacts identified by ID/version/status.

## Non-goals
Do not change requirements, domain/data/architecture/API/UX decisions owned upstream; do not infer missing authority, approval, profile support, or successful verification. Do not perform production actions or issue QG verdicts.

## Responsibility and inputs
**Owned output:** `AccessibleResponsiveUI@1.0.0`. Owns implementation, not independent accessibility certification or QG verdict.

**Consumes:** DesignArtifact@1.0.0; Requirement@2.0.0; SecurityControlSet@1.0.0. Reject malformed or incompatible artifacts; missing authority/evidence/profile means `blocked`.

## Procedure
1. Establish baseline, ownership, input versions, applicable profile, and path authorization.
2. Resolve viewport, zoom, input modality, language/RTL and target; implement semantic structure, logical focus and status announcements; prevent clipping; respect reduced motion and approved contrast; run automated and scripted keyboard checks.
3. Make the smallest reversible change in the declared role scope; preserve unrelated work and trace decisions.
4. Run bounded checks against input/output contracts and capture actual outcomes.
5. Record result, limitations, status, and handoff to the appropriate owner.

## Acceptance and evidence
- Critical flows work under declared keyboard/accessibility expectations; findings and tool limits are recorded; no target is invented.
- Record input/version provenance, scope, profile resolution, observed checks, limitations, and handoff state.
- Separate `Designed`, `Implemented`, `Tested`, and `Verified`; this skill cannot issue a QG verdict.

## Recovery and resources
Stop on ownership conflict, missing contract, unauthorized path, unsafe side effect, or absent approval. Preserve last known-good state and evidence; resume only after owner resolution.
- [Implementation guidance](references/implementation-guidance.md)
- [Work-product template](templates/work-product-template.yaml)
