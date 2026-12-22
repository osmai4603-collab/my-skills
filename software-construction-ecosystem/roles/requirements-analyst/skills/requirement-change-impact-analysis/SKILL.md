---
name: requirement-change-impact-analysis
description: >-
  Use when performing requirement change impact analysis within the requirements-analyst role; creates scoped, traceable outputs and explicit handoffs.
---

# Requirement Change Impact Analysis

**Skill ID:** `software-construction.skill.requirement-change-impact-analysis` · **Version:** `1.0.0` · **Status:** Draft / NOT ASSESSED
**Parent role:** `software-construction.role.requirements-analyst` · **Standard:** `ROLE-PACKAGE-STANDARD-v1.0.0` and `SKL-STD-001 v1.2.0`
**Primary archetype:** `Diagnostic / Troubleshooting`

## Purpose and activation

Assess the direct and transitive impact of a proposed change against the current baseline and linked contracts/design/tests.
Use this skill only when the task falls within the parent role's permissions and a current, versioned input context is available. It may work independently within its atomic output; it does not grant new authority.

## Inputs

- `RequirementsBaseline@1.0.0` — validate owner, version, scope, provenance, and applicability before use.
- `ChangeRequest@1.0.0` — validate owner, version, scope, provenance, and applicability before use.

## Scope and procedure

Compare baseline versions; identify affected and potentially affected requirement links; classify compatibility, risk, evidence gaps, and decision owners.

1. Confirm requester authority, task boundary, baseline version, allowed workspace paths, lifecycle mode, and non-goals.
2. Resolve applicable profiles and source versions; record unknowns and conflicts rather than infer facts.
3. Inspect the linked source artifacts and record identifiers, versions, evidence provenance, and limitations.
4. Produce the bounded deliverable using `templates/output-template.md`; preserve requirement/domain/source links.
5. Check completeness, internal consistency, acceptance criteria, and assigned owner boundaries.
6. Record validation evidence and residual uncertainty; update only authorized scoped artifacts.
7. Handoff to the named downstream owner; retain state until acceptance, rejection, or blocker disposition is recorded.

## Outputs and acceptance

- `RequirementChangeImpactRecord@1.0.0` — Change-impact record with before/after references, affected owners, recommended sequencing, required approvals, and rollback/recovery conditions.

A result is complete only when its identifiers, versions, source links, assumptions, review/approval state, validation evidence, and limitations are recorded. `Designed`, `Reviewed`, `Tested`, and `Verified` are distinct states; documentation alone is not proof.

## Out of scope and escalation

Analysis is not approval. Block if baseline or change authority is unresolved; hand off API/data changes to their owners.
Do not exceed `ROLE.yaml` scope, change adjacent-owner decisions, imply approval, or issue QG-1..QG-7 verdicts. If a required decision, source, profile, or permission is absent or contradictory, mark the affected work `BLOCKED`, preserve context, and use `methods/sop-blocker-escalation.md`.

## References and templates

Load `references/decision-checklist.md` for domain checks and `templates/output-template.md` for the minimum artifact record. Follow role policies and applicable shared contract schemas.
