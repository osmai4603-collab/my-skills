---
name: technology-selection-and-architecture-governance
description: >-
  Use when compare technology options against explicit constraints and maintain proportionate architecture decision and exception governance. Do not use for implementation, independent
  audit verdicts, or work outside the owning role's write scope.
---

# Technology Selection and Architecture Governance

**Skill ID:** `software-construction.skill.technology-selection-and-architecture-governance`  
**Skill version:** `1.0.0` · **Lifecycle:** Draft · **Capability:** NOT ASSESSED  
**Primary archetype:** `Design / Specification` · **Standard:** `SKL-STD-001 v1.2.0`

## Responsibility and applicability

Compare technology options against explicit constraints and maintain proportionate architecture decision and exception governance. Apply to an approved system or context and a recorded baseline. Required inputs: quality scenarios, approved constraints, candidate technology evidence, lifecycle and support requirements.

Use this skill for a bounded design request with an accountable decision owner. Do not use it to redefine another role's source of truth, implement the design, claim conformance, or issue any QG verdict.

## Ownership and boundaries

- **Sole owned output:** `TechnologyDecisionRecord@1.0.0`; the role owns the design record, not downstream implementation.
- **Output location:** `docs/architecture/technology-decisions/` (within the role's explicitly scoped write patterns).
- **Consumes:** role-approved input contracts listed in `../../contracts/consumes.yaml`; confirm versions, source, profile, acceptance evidence, and ownership before use.
- **Does not own:** requirement meaning / baseline, domain semantics, persistence execution, wire consumers' code, operational release, or independent assessment.

## Procedure

1. Confirm task scope, decision owner, authorization, profile resolution, accepted inputs, and the target output path. Preserve the existing workspace state.
2. Capture source references and distinguish observed fact, stakeholder assertion, inference, assumption, and unknown.
3. Perform the focused design work:
   1. Define decision scope, must-meet constraints, evaluation criteria, lifecycle horizon, and accountable approvers.
   2. Shortlist viable options using traceable evidence for support, compatibility, skills, cost, security, and operations.
   3. Compare trade-offs with uncertainty and sensitivity; distinguish facts from vendor or team claims.
   4. Record selection, rejected alternatives, conditions, review trigger, and migration / exit considerations.
   5. Define governance for standards, waivers, expiry, and re-evaluation; route security/legal approvals to owners.
4. Use [`templates/design-record.md`](templates/design-record.md); record alternatives and material trade-offs rather than hiding uncertainty.
5. Review the result against the acceptance checks below, update only the owned design artifact, and prepare a contract-based handoff.

## Quality and evidence

Accept only when all are true:
- Criteria are linked to requirements or quality scenarios and no unsupported preference is disguised as evidence.
- Decision owner, human approval, expiration / review trigger, and exception path are explicit.
- Selection does not authorize procurement, deployment, license acceptance, or production change.
- Artifact ID, version, lifecycle status, owner, inputs, profile resolution, source refs, validation scope, limitations, and evidence refs are present.
- Validation states what was actually checked and by which method; `not_assessed` is retained where no test or independent review occurred.

## Context profiles

Resolve role profiles using `../../profiles/supported-profiles.yaml`. Intersect profile constraints; do not silently override conflicts or elevate skill permissions. Unknown, draft, unsupported, or conflicting profiles block only the affected design decision and must be recorded for the authorized owner.

## Handoff

Send the output and traceable evidence using `../../contracts/handoffs.md`. State accepted, rejected, blocked, or completed explicitly. Retain the sender's record and evidence after rejection; route implementation to its owning role.

## References and template

- [`references/decision-guide.md`](references/decision-guide.md)
- [`templates/design-record.md`](templates/design-record.md)
- `../../policies/ownership-boundaries.md` and `../../policies/rules-catalog.md`
