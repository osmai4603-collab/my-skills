---
name: conceptual-logical-physical-modeling
description: >-
  Use when specify data concepts and progressively detailed models, ownership, and systems of record for implementation by data and software teams. Do not use for implementation, independent
  audit verdicts, or work outside the owning role's write scope.
---

# Conceptual, Logical, and Physical Data Modeling

**Skill ID:** `software-construction.skill.conceptual-logical-physical-modeling`  
**Skill version:** `1.0.0` · **Lifecycle:** Draft · **Capability:** NOT ASSESSED  
**Primary archetype:** `Design / Specification` · **Standard:** `SKL-STD-001 v1.2.0`

## Responsibility and applicability

Specify data concepts and progressively detailed models, ownership, and systems of record for implementation by data and software teams. Apply to an approved system or context and a recorded baseline. Required inputs: approved domain concepts and invariants, requirements, data ownership evidence, technology constraints.

Use this skill for a bounded design request with an accountable decision owner. Do not use it to redefine another role's source of truth, implement the design, claim conformance, or issue any QG verdict.

## Ownership and boundaries

- **Sole owned output:** `DataModelsAndOwnership@1.0.0`; the role owns the design record, not downstream implementation.
- **Output location:** `docs/data-architecture/models/` (within the role's explicitly scoped write patterns).
- **Consumes:** role-approved input contracts listed in `../../contracts/consumes.yaml`; confirm versions, source, profile, acceptance evidence, and ownership before use.
- **Does not own:** requirement meaning / baseline, domain semantics, persistence execution, wire consumers' code, operational release, or independent assessment.

## Procedure

1. Confirm task scope, decision owner, authorization, profile resolution, accepted inputs, and the target output path. Preserve the existing workspace state.
2. Capture source references and distinguish observed fact, stakeholder assertion, inference, assumption, and unknown.
3. Perform the focused design work:
   1. Build a conceptual view of data subjects, business relationships, ownership, and system-of-record candidates.
   2. Derive a logical model with entities, identifiers, cardinalities, lifecycle, and integrity semantics.
   3. Map the logical model to a proposed physical representation only where technology and workload evidence justify it.
   4. Record mappings between domain concepts, stored representations, and wire contracts without equating them.
   5. Trace assumptions and decisions; request domain owner confirmation for semantic ambiguity.
4. Use [`templates/design-record.md`](templates/design-record.md); record alternatives and material trade-offs rather than hiding uncertainty.
5. Review the result against the acceptance checks below, update only the owned design artifact, and prepare a contract-based handoff.

## Quality and evidence

Accept only when all are true:
- Conceptual, logical, and physical concerns are labeled separately and trace to their sources.
- Each data domain has an owner and system-of-record rationale; duplicates and synchronization are explicit.
- Physical design is a proposal only; no DDL, migration code, or production data changes are created.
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
