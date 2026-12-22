# مقترح المهارة (Skill Proposal) — Domain Modeling Engineer

**Proposal ID:** `DME-PROP-001` | **Version:** `1.0.0` | **Decision:** `Proceed to controlled pilot; approval pending`

## المشكلة and value

Projects with material business complexity need a reliable owner for domain semantics. Requirements describe needs; architecture selects solution structures; data architecture owns persistence representation; API specialists own interface contracts. Without a domain-modeling owner, business meaning, invariants and context boundaries can be guessed or duplicated.

## Independence rationale

This is a distinct Design / Specification responsibility because its subject is domain knowledge and DDD modeling, its evidence is business/process/domain evidence, and its outputs are domain models and semantic decisions. It extends neither requirements analysis nor solution architecture, data design or API design.

## Intended users

Domain experts, business analysts, product owners, solution/domain architects, software engineers and QA participating in complex domain discovery or evolution.

## Primary responsibility

Produce traceable domain semantics and strategic/tactical DDD models. It does not approve requirements, architecture, storage, API or implementation.

## Profiles

Greenfield, Brownfield/Legacy, Modular Monolith, Distributed/Multi-context, Regulated/High-assurance, and Discovery-only; see `../references/context-profiles.md`. These are design profiles, not certified support claims.

## Required capabilities and evidence

Terminology extraction, source conflict handling, process discovery, subdomain classification, context boundary reasoning, context mapping, tactical modeling, traceability, domain-owner validation and structured handoff. Capability must be demonstrated by evaluation scenarios; documentation alone is insufficient.

## المخاطر and dependencies

Risks include invented invariants, false context boundaries, over-modeling, confusing DDD boundaries with deployment units, treating EventStorming color as truth, and source prompt injection. Dependencies include domain evidence and qualified reviewers.

## Permissions and tools

Default read-only access to supplied project documents. No network, database, source-code modification, deployment or external side effects are required. Write only to an explicitly authorized output location.

## المخرجات consumed/produced

Produces Domain Model Package and Handoff; consumes requirements, business documents, process evidence and existing models. Shared contract gaps must be reported, not bypassed.

## Measurement

Use evaluation rubric in `../evaluations/scoring-rubric.md`; measure semantic correctness, traceability, boundary rationale, invariant validity, coverage, uncertainty handling, contract validity and handoff quality.

## Decision

`Proceed` to controlled implementation and independent evaluation. `Approved` and operational support are not claimed.
