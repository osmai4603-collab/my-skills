---
name: brownfield-discovery-and-debt
description: >-
  Use when build an evidence-based as-is architecture baseline and prioritize architectural debt without confusing observation with redesign. Do not use for implementation, independent
  audit verdicts, or work outside the owning role's write scope.
---

# Brownfield Discovery and Technical Debt

**Skill ID:** `software-construction.skill.brownfield-discovery-and-debt`  
**Skill version:** `1.0.0` · **Lifecycle:** Draft · **Capability:** NOT ASSESSED  
**Primary archetype:** `Design / Specification` · **Standard:** `SKL-STD-001 v1.2.0`

## Responsibility and applicability

Build an evidence-based as-is architecture baseline and prioritize architectural debt without confusing observation with redesign. Apply to an approved system or context and a recorded baseline. Required inputs: workspace and system inventory, existing architecture records, runtime / deployment evidence, approved change scope.

Use this skill for a bounded design request with an accountable decision owner. Do not use it to redefine another role's source of truth, implement the design, claim conformance, or issue any QG verdict.

## Ownership and boundaries

- **Sole owned output:** `ArchitectureDebtAssessment@1.0.0`; the role owns the design record, not downstream implementation.
- **Output location:** `docs/architecture/debt/` (within the role's explicitly scoped write patterns).
- **Consumes:** role-approved input contracts listed in `../../contracts/consumes.yaml`; confirm versions, source, profile, acceptance evidence, and ownership before use.
- **Does not own:** requirement meaning / baseline, domain semantics, persistence execution, wire consumers' code, operational release, or independent assessment.

## Procedure

1. Confirm task scope, decision owner, authorization, profile resolution, accepted inputs, and the target output path. Preserve the existing workspace state.
2. Capture source references and distinguish observed fact, stakeholder assertion, inference, assumption, and unknown.
3. Perform the focused design work:
   1. Inventory accessible repositories, services, dependencies, configurations, and existing architecture documentation.
   2. Capture a reproducible as-is baseline with provenance; label unknowns instead of treating missing evidence as absence.
   3. Compare observed structure with intended constraints and record deviations with impact and confidence.
   4. Prioritize debt by evidence-backed risk, change cost, operational consequence, and remediation dependencies.
   5. Propose bounded options and rollback / discovery needs; preserve baseline and refer implementation to owning teams.
4. Use [`templates/design-record.md`](templates/design-record.md); record alternatives and material trade-offs rather than hiding uncertainty.
5. Review the result against the acceptance checks below, update only the owned design artifact, and prepare a contract-based handoff.

## Quality and evidence

Accept only when all are true:
- Observations distinguish direct evidence, inference, and unknowns and cite version / path / date.
- Debt items include impact, confidence, owner, dependencies, and a rationale for priority.
- No repository-wide cleanup, refactor, migration, or code modification is performed under discovery authority.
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
