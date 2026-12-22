---
name: design-handoff-and-fidelity-review
description: >-
  Use when performing design handoff and fidelity review within the ux-ui-designer role; creates scoped, traceable outputs and explicit handoffs.
---

# Design Handoff and Fidelity Review

**Skill ID:** `software-construction.skill.design-handoff-and-fidelity-review` · **Version:** `1.0.0` · **Status:** Draft / NOT ASSESSED
**Parent role:** `software-construction.role.ux-ui-designer` · **Standard:** `ROLE-PACKAGE-STANDARD-v1.0.0` and `SKL-STD-001 v1.2.0`
**Primary archetype:** `Design / Specification`

## Purpose and activation

Package versioned design decisions for frontend implementation and review observed implementation fidelity without taking implementation ownership.
Use this skill only when the task falls within the parent role's permissions and a current, versioned input context is available. It may work independently within its atomic output; it does not grant new authority.

## Inputs

- `DesignArtifact@1.0.0` — validate owner, version, scope, provenance, and applicability before use.
- `Requirement@2.0.0` — validate owner, version, scope, provenance, and applicability before use.
- `ProjectContext@1.0.0` — validate owner, version, scope, provenance, and applicability before use.

## Scope and procedure

Handoff completeness; source requirement links; component/state/token references; responsive/localization/accessibility notes; discrepancy severity and ownership.

1. Confirm requester authority, task boundary, baseline version, allowed workspace paths, lifecycle mode, and non-goals.
2. Resolve applicable profiles and source versions; record unknowns and conflicts rather than infer facts.
3. Inspect the linked source artifacts and record identifiers, versions, evidence provenance, and limitations.
4. Produce the bounded deliverable using `templates/output-template.md`; preserve requirement/domain/source links.
5. Check completeness, internal consistency, acceptance criteria, and assigned owner boundaries.
6. Record validation evidence and residual uncertainty; update only authorized scoped artifacts.
7. Handoff to the named downstream owner; retain state until acceptance, rejection, or blocker disposition is recorded.

## Outputs and acceptance

- `FrontendHandoff@1.0.0` — Frontend-ready DesignArtifact package and evidence-backed fidelity findings with owner, impact, acceptance condition, and recheck trigger.
- `FidelityReviewRecord@1.0.0` — Frontend-ready DesignArtifact package and evidence-backed fidelity findings with owner, impact, acceptance condition, and recheck trigger.

A result is complete only when its identifiers, versions, source links, assumptions, review/approval state, validation evidence, and limitations are recorded. `Designed`, `Reviewed`, `Tested`, and `Verified` are distinct states; documentation alone is not proof.

## Out of scope and escalation

Frontend engineer owns code and implementation fixes. Report deviations; do not patch production code or silently change design approval.
Do not exceed `ROLE.yaml` scope, change adjacent-owner decisions, imply approval, or issue QG-1..QG-7 verdicts. If a required decision, source, profile, or permission is absent or contradictory, mark the affected work `BLOCKED`, preserve context, and use `methods/sop-blocker-escalation.md`.

## References and templates

Load `references/decision-checklist.md` for domain checks and `templates/output-template.md` for the minimum artifact record. Follow role policies and applicable shared contract schemas.
