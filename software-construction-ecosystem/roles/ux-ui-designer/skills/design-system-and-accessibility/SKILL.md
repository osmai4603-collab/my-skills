---
name: design-system-and-accessibility
description: >-
  Use when performing design system and accessibility within the ux-ui-designer role; creates scoped, traceable outputs and explicit handoffs.
---

# Design System and Accessibility

**Skill ID:** `software-construction.skill.design-system-and-accessibility` · **Version:** `1.0.0` · **Status:** Draft / NOT ASSESSED
**Parent role:** `software-construction.role.ux-ui-designer` · **Standard:** `ROLE-PACKAGE-STANDARD-v1.0.0` and `SKL-STD-001 v1.2.0`
**Primary archetype:** `Design / Specification`

## Purpose and activation

Define coherent visual tokens, reusable design patterns, responsive behavior, and accessibility-by-design requirements.
Use this skill only when the task falls within the parent role's permissions and a current, versioned input context is available. It may work independently within its atomic output; it does not grant new authority.

## Inputs

- `Requirement@2.0.0` — validate owner, version, scope, provenance, and applicability before use.
- `ProjectContext@1.0.0` — validate owner, version, scope, provenance, and applicability before use.
- `DesignArtifact@1.0.0` — validate owner, version, scope, provenance, and applicability before use.

## Scope and procedure

Token semantics and usage; component variants; contrast/typography/focus/target-size/semantics guidance; localization and RTL; responsive breakpoints and evidence limits.

1. Confirm requester authority, task boundary, baseline version, allowed workspace paths, lifecycle mode, and non-goals.
2. Resolve applicable profiles and source versions; record unknowns and conflicts rather than infer facts.
3. Inspect the linked source artifacts and record identifiers, versions, evidence provenance, and limitations.
4. Produce the bounded deliverable using `templates/output-template.md`; preserve requirement/domain/source links.
5. Check completeness, internal consistency, acceptance criteria, and assigned owner boundaries.
6. Record validation evidence and residual uncertainty; update only authorized scoped artifacts.
7. Handoff to the named downstream owner; retain state until acceptance, rejection, or blocker disposition is recorded.

## Outputs and acceptance

- `DesignSystemSpecification@1.0.0` — Versioned design-system specification and accessibility checklist mapped to flows/components and requirement IDs.
- `AccessibilityDesignRecord@1.0.0` — Versioned design-system specification and accessibility checklist mapped to flows/components and requirement IDs.

A result is complete only when its identifiers, versions, source links, assumptions, review/approval state, validation evidence, and limitations are recorded. `Designed`, `Reviewed`, `Tested`, and `Verified` are distinct states; documentation alone is not proof.

## Out of scope and escalation

Design guidance is not implementation or a conformance verdict. State exact standard/version/profile and defer verification to authorized testing/audit.
Do not exceed `ROLE.yaml` scope, change adjacent-owner decisions, imply approval, or issue QG-1..QG-7 verdicts. If a required decision, source, profile, or permission is absent or contradictory, mark the affected work `BLOCKED`, preserve context, and use `methods/sop-blocker-escalation.md`.

## References and templates

Load `references/decision-checklist.md` for domain checks and `templates/output-template.md` for the minimum artifact record. Follow role policies and applicable shared contract schemas.
