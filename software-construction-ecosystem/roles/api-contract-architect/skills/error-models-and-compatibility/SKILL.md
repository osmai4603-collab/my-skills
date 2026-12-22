---
name: error-models-and-compatibility
description: >-
  Use when define stable error semantics and versioning / compatibility policy across synchronous and asynchronous contracts. Do not use for implementation, independent
  audit verdicts, or work outside the owning role's write scope.
---

# Error Models and Compatibility

**Skill ID:** `software-construction.skill.error-models-and-compatibility`  
**Skill version:** `1.0.0` · **Lifecycle:** Draft · **Capability:** NOT ASSESSED  
**Primary archetype:** `Design / Specification` · **Standard:** `SKL-STD-001 v1.2.0`

## Responsibility and applicability

Define stable error semantics and versioning / compatibility policy across synchronous and asynchronous contracts. Apply to an approved system or context and a recorded baseline. Required inputs: synchronous and asynchronous contract drafts, consumer expectations, operational failure cases, release policy.

Use this skill for a bounded design request with an accountable decision owner. Do not use it to redefine another role's source of truth, implement the design, claim conformance, or issue any QG verdict.

## Ownership and boundaries

- **Sole owned output:** `APIErrorAndCompatibilityPolicy@1.0.0`; the role owns the design record, not downstream implementation.
- **Output location:** `contracts/api/policies/errors/` (within the role's explicitly scoped write patterns).
- **Consumes:** role-approved input contracts listed in `../../contracts/consumes.yaml`; confirm versions, source, profile, acceptance evidence, and ownership before use.
- **Does not own:** requirement meaning / baseline, domain semantics, persistence execution, wire consumers' code, operational release, or independent assessment.

## Procedure

1. Confirm task scope, decision owner, authorization, profile resolution, accepted inputs, and the target output path. Preserve the existing workspace state.
2. Capture source references and distinguish observed fact, stakeholder assertion, inference, assumption, and unknown.
3. Perform the focused design work:
   1. Inventory expected validation, authorization, conflict, dependency, throttling, and transient failure categories.
   2. Define stable machine-readable error codes and response / event fields, correlation, safe detail, and retryability.
   3. Set compatibility rules for requiredness, enum expansion, field removal, semantics, and version changes.
   4. Specify consumer-driven validation, deprecation notice, migration window, replacement, and removal criteria.
   5. Record breaking-change approval owner and test evidence required before release.
4. Use [`templates/design-record.md`](templates/design-record.md); record alternatives and material trade-offs rather than hiding uncertainty.
5. Review the result against the acceptance checks below, update only the owned design artifact, and prepare a contract-based handoff.

## Quality and evidence

Accept only when all are true:
- Errors are distinguishable by stable code and provide actionable but non-sensitive information.
- Retryability and client action are explicit; internal implementation detail and secrets are excluded.
- Compatibility claims identify affected consumers and evidence; breaking changes are never silent.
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
