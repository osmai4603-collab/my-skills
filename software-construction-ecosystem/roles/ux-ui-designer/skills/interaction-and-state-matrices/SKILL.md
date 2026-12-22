---
name: interaction-and-state-matrices
description: >-
  Use when performing interaction and state matrices within the ux-ui-designer role; creates scoped, traceable outputs and explicit handoffs.
---

# Interaction and State Matrices

**Skill ID:** `software-construction.skill.interaction-and-state-matrices` · **Version:** `1.0.0` · **Status:** Draft / NOT ASSESSED
**Parent role:** `software-construction.role.ux-ui-designer` · **Standard:** `ROLE-PACKAGE-STANDARD-v1.0.0` and `SKL-STD-001 v1.2.0`
**Primary archetype:** `Design / Specification`

## Purpose and activation

Specify actionable interactions and all user-visible states for each flow and component, including recovery and edge cases.
Use this skill only when the task falls within the parent role's permissions and a current, versioned input context is available. It may work independently within its atomic output; it does not grant new authority.

## Inputs

- `Requirement@2.0.0` — validate owner, version, scope, provenance, and applicability before use.
- `DomainModel@1.0.0` — validate owner, version, scope, provenance, and applicability before use.
- `DesignArtifact@1.0.0` — validate owner, version, scope, provenance, and applicability before use.

## Scope and procedure

State transitions; loading/empty/success/error/validation/disabled/permission-denied/offline states; keyboard/focus behavior; system response and acceptance mapping.

1. Confirm requester authority, task boundary, baseline version, allowed workspace paths, lifecycle mode, and non-goals.
2. Resolve applicable profiles and source versions; record unknowns and conflicts rather than infer facts.
3. Inspect the linked source artifacts and record identifiers, versions, evidence provenance, and limitations.
4. Produce the bounded deliverable using `templates/output-template.md`; preserve requirement/domain/source links.
5. Check completeness, internal consistency, acceptance criteria, and assigned owner boundaries.
6. Record validation evidence and residual uncertainty; update only authorized scoped artifacts.
7. Handoff to the named downstream owner; retain state until acceptance, rejection, or blocker disposition is recorded.

## Outputs and acceptance

- `InteractionSpecification@1.0.0` — Per-flow state matrix with trigger, precondition, transition, feedback, recovery, requirement link, and unresolved dependency.
- `StateMatrix@1.0.0` — Per-flow state matrix with trigger, precondition, transition, feedback, recovery, requirement link, and unresolved dependency.

A result is complete only when its identifiers, versions, source links, assumptions, review/approval state, validation evidence, and limitations are recorded. `Designed`, `Reviewed`, `Tested`, and `Verified` are distinct states; documentation alone is not proof.

## Out of scope and escalation

Do not invent API/domain behavior. Record unavailable states as dependency questions for API, requirements, or frontend owners.
Do not exceed `ROLE.yaml` scope, change adjacent-owner decisions, imply approval, or issue QG-1..QG-7 verdicts. If a required decision, source, profile, or permission is absent or contradictory, mark the affected work `BLOCKED`, preserve context, and use `methods/sop-blocker-escalation.md`.

## References and templates

Load `references/decision-checklist.md` for domain checks and `templates/output-template.md` for the minimum artifact record. Follow role policies and applicable shared contract schemas.
