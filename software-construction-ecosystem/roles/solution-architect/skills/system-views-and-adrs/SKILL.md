---
name: system-views-and-adrs
description: >-
  Use when describe system structure through stakeholder-appropriate views and preserve consequential choices as traceable decisions. Do not use for implementation, independent
  audit verdicts, or work outside the owning role's write scope.
---

# System Views and Architecture Decision Records

**Skill ID:** `software-construction.skill.system-views-and-adrs`  
**Skill version:** `1.0.0` · **Lifecycle:** Draft · **Capability:** NOT ASSESSED  
**Primary archetype:** `Design / Specification` · **Standard:** `SKL-STD-001 v1.2.0`

## Responsibility and applicability

Describe system structure through stakeholder-appropriate views and preserve consequential choices as traceable decisions. Apply to an approved system or context and a recorded baseline. Required inputs: approved requirements baseline, domain context map, project constraints, and decision authority.

Use this skill for a bounded design request with an accountable decision owner. Do not use it to redefine another role's source of truth, implement the design, claim conformance, or issue any QG verdict.

## Ownership and boundaries

- **Sole owned output:** `SystemArchitectureViews@1.0.0`; the role owns the design record, not downstream implementation.
- **Output location:** `docs/architecture/views/` (within the role's explicitly scoped write patterns).
- **Consumes:** role-approved input contracts listed in `../../contracts/consumes.yaml`; confirm versions, source, profile, acceptance evidence, and ownership before use.
- **Does not own:** requirement meaning / baseline, domain semantics, persistence execution, wire consumers' code, operational release, or independent assessment.

## Procedure

1. Confirm task scope, decision owner, authorization, profile resolution, accepted inputs, and the target output path. Preserve the existing workspace state.
2. Capture source references and distinguish observed fact, stakeholder assertion, inference, assumption, and unknown.
3. Perform the focused design work:
   1. Identify stakeholders, concerns, system scope, and the views needed to answer their questions.
   2. Establish context, container, and component boundaries at only the detail needed for the decision.
   3. Show responsibilities, dependencies, trust or data-flow boundaries, and external systems consistently across views.
   4. Record each material choice as an ADR with status, context, alternatives, rationale, consequences, and evidence.
   5. Cross-check views and ADRs against requirements, domain ownership, and downstream data/API handoffs.
4. Use [`templates/design-record.md`](templates/design-record.md); record alternatives and material trade-offs rather than hiding uncertainty.
5. Review the result against the acceptance checks below, update only the owned design artifact, and prepare a contract-based handoff.

## Quality and evidence

Accept only when all are true:
- Each view states scope, legend, audience, and source; diagrams agree on component identities and dependencies.
- Each accepted ADR names alternatives and consequences and has a single decision owner.
- Views do not imply implementation or verification that has not occurred.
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
