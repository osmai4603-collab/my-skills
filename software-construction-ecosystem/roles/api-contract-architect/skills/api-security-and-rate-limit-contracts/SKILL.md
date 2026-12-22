---
name: api-security-and-rate-limit-contracts
description: >-
  Use when declare wire-level authentication, authorization, data exposure, abuse controls, and rate-limit behavior for implementation and security review. Do not use for implementation, independent
  audit verdicts, or work outside the owning role's write scope.
---

# API Security and Rate-Limit Contracts

**Skill ID:** `software-construction.skill.api-security-and-rate-limit-contracts`  
**Skill version:** `1.0.0` · **Lifecycle:** Draft · **Capability:** NOT ASSESSED  
**Primary archetype:** `Design / Specification` · **Standard:** `SKL-STD-001 v1.2.0`

## Responsibility and applicability

Declare wire-level authentication, authorization, data exposure, abuse controls, and rate-limit behavior for implementation and security review. Apply to an approved system or context and a recorded baseline. Required inputs: API surface, consumer identities, data classification, threat-model inputs, availability / quota requirements.

Use this skill for a bounded design request with an accountable decision owner. Do not use it to redefine another role's source of truth, implement the design, claim conformance, or issue any QG verdict.

## Ownership and boundaries

- **Sole owned output:** `APISecurityAndRateLimitContract@1.0.0`; the role owns the design record, not downstream implementation.
- **Output location:** `contracts/api/policies/security-rate-limits/` (within the role's explicitly scoped write patterns).
- **Consumes:** role-approved input contracts listed in `../../contracts/consumes.yaml`; confirm versions, source, profile, acceptance evidence, and ownership before use.
- **Does not own:** requirement meaning / baseline, domain semantics, persistence execution, wire consumers' code, operational release, or independent assessment.

## Procedure

1. Confirm task scope, decision owner, authorization, profile resolution, accepted inputs, and the target output path. Preserve the existing workspace state.
2. Capture source references and distinguish observed fact, stakeholder assertion, inference, assumption, and unknown.
3. Perform the focused design work:
   1. Map operations and channels to consumer identities, authentication schemes, authorization requirements, and trust boundaries.
   2. Specify scopes / permissions and object-level authorization expectations using approved policy; do not invent access rights.
   3. Declare sensitive-data handling, transport expectations, security-related errors, and auditability requirements.
   4. Define quota dimensions, limit behavior, response metadata, retry guidance, burst / sustained windows, and exception owner.
   5. Submit security assumptions and contract draft to Security Engineering and verify compatibility with consumer requirements.
4. Use [`templates/design-record.md`](templates/design-record.md); record alternatives and material trade-offs rather than hiding uncertainty.
5. Review the result against the acceptance checks below, update only the owned design artifact, and prepare a contract-based handoff.

## Quality and evidence

Accept only when all are true:
- Each operation / channel declares applicable security and data exposure requirements or an explicit reason for public access.
- Rate-limit units, scope, window, response behavior, and exception authority are unambiguous.
- The contract specifies requirements only; it does not implement or independently approve security controls.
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
