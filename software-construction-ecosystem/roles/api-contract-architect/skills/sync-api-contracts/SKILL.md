---
name: sync-api-contracts
description: >-
  Use when specify consumer-facing request/response and interaction semantics for synchronous protocols without implementing endpoints. Do not use for implementation, independent
  audit verdicts, or work outside the owning role's write scope.
---

# Synchronous API Contracts

**Skill ID:** `software-construction.skill.sync-api-contracts`  
**Skill version:** `1.0.0` · **Lifecycle:** Draft · **Capability:** NOT ASSESSED  
**Primary archetype:** `Design / Specification` · **Standard:** `SKL-STD-001 v1.2.0`

## Responsibility and applicability

Specify consumer-facing request/response and interaction semantics for synchronous protocols without implementing endpoints. Apply to an approved system or context and a recorded baseline. Required inputs: approved use cases, consumer classes, domain terms, system boundaries, and compatibility requirements.

Use this skill for a bounded design request with an accountable decision owner. Do not use it to redefine another role's source of truth, implement the design, claim conformance, or issue any QG verdict.

## Ownership and boundaries

- **Sole owned output:** `SynchronousAPIContract@1.0.0`; the role owns the design record, not downstream implementation.
- **Output location:** `contracts/api/openapi/` (within the role's explicitly scoped write patterns).
- **Consumes:** role-approved input contracts listed in `../../contracts/consumes.yaml`; confirm versions, source, profile, acceptance evidence, and ownership before use.
- **Does not own:** requirement meaning / baseline, domain semantics, persistence execution, wire consumers' code, operational release, or independent assessment.

## Procedure

1. Confirm task scope, decision owner, authorization, profile resolution, accepted inputs, and the target output path. Preserve the existing workspace state.
2. Capture source references and distinguish observed fact, stakeholder assertion, inference, assumption, and unknown.
3. Perform the focused design work:
   1. Identify consumers, protocol, service identity, operations, and approved use cases.
   2. Specify request and response semantics, schemas, requiredness, identifiers, pagination, concurrency, and idempotency where applicable.
   3. Define authentication / authorization declarations and data exposure constraints in coordination with security and data owners.
   4. Document protocol behavior, versioning, compatibility, and examples; keep wire schemas independent from physical storage.
   5. Validate specification syntax and semantic consistency with a suitable local tool; record tool and version.
4. Use [`templates/design-record.md`](templates/design-record.md); record alternatives and material trade-offs rather than hiding uncertainty.
5. Review the result against the acceptance checks below, update only the owned design artifact, and prepare a contract-based handoff.

## Quality and evidence

Accept only when all are true:
- Each operation maps to an approved use case and has stable identity, request / response, and documented status behavior.
- Schemas express nullability, formats, constraints, and examples without copying database tables blindly.
- Contract authoring does not implement or claim the endpoint, client, or security control.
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
