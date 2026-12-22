# Software Construction Skills Ecosystem

- **Ecosystem version:** `0.6.1`
- **Status:** `Expanded Draft — Not Approved`
- **Date:** `2026-12-20`
- **Skill construction standard:** `SKL-STD-001 v1.2.0` (`Published — Engineering Reference`; separate from Runtime capability and skill quality assessment)

## Purpose

A modular ecosystem of skills that design, construct, integrate and prepare software systems. It complements but does not replace the seven `software-levels` auditing skills.

## What's new in 0.2.0

- Rebased the working governance reference from `SKL-STD-001 v1.1.0` to the supplied `v1.2.0` while preserving `v1.1.0` for history.
- Added `data-architecture-engineer` and `api-integration-contract-engineer` as Design / Specification skills.
- Added `backend-construction-engineer` and `frontend-construction-engineer` as Construction / Implementation skills.
- Added versioned artifact contracts, Profile Resolution and Change Set v1.1 contract support.
- Updated ownership, architecture, QG routing, roadmap and package validation.

## Current skill inventory

The ecosystem contains **13 specialist skills** and one separate `software-construction-orchestrator` coordination skill. The Orchestrator is not counted as a fourteenth specialist.

| # | Skill | Primary Archetype | Current state |
|---:|---|---|---|
| 1 | `system-requirements-engineer` | Design / Specification | Upgraded to v0.2.0; Draft / NOT ASSESSED; independent evaluation pending |
| 2 | `domain-modeling-engineer` | Design / Specification | Upgraded to v0.2.0; Draft / NOT ASSESSED; independent evaluation pending |
| 3 | `solution-architecture-engineer` | Design / Specification | Foundational pilot; preserved, not re-evaluated in this workstream |
| 4 | `data-architecture-engineer` | Design / Specification | Draft v0.1.0; independent evaluation pending |
| 5 | `api-integration-contract-engineer` | Design / Specification | Draft v0.1.0; independent evaluation pending |
| 6 | `ux-ui-design-engineer` | Design / Specification | Draft v0.1.0; independent evaluation pending |
| 7 | `backend-construction-engineer` | Construction / Implementation | Draft v0.1.0; independent evaluation pending |
| 8 | `frontend-construction-engineer` | Construction / Implementation | Draft v0.1.0; independent evaluation pending |
| 9 | `system-integration-engineer` | Construction / Implementation | Draft v0.1.0; independent evaluation pending |
| 10 | `quality-engineering` | Construction / Implementation | Draft v0.1.0; independent evaluation pending |
| 11 | `security-engineering` | Design / Specification | Draft v0.1.0; independent evaluation pending |
| 12 | `platform-delivery-engineering` | Construction / Implementation | Draft v0.1.0; independent evaluation pending |
| 13 | `observability-operations-engineering` | Construction / Implementation | Draft v0.1.0; independent evaluation pending |
| — | `software-construction-orchestrator` | Orchestration / Workflow | Separate coordination skill v0.1.0; independent evaluation pending |

## v1.2.0 application traceability

- `docs/SKL-STD-001-v1.2.0-APPLICATION-MATRIX.md`
- `docs/IMPLEMENTATION_STATUS.md`

## Architecture and boundaries

- `architecture/SOFTWARE_CONSTRUCTION_SKILLS_ARCHITECTURE.md`
- `architecture/SKILL_OWNERSHIP_AND_BOUNDARY_MATRIX.md`
- `architecture/ARCHITECTURE_DECISIONS.md`

## Shared contracts

Machine-readable contracts use JSON Schema Draft 2020-12. Contract versions are independent of skill versions. `Requirement@1.0.0` remains unchanged for legacy consumers; the upgraded System Requirements Engineer emits `Requirement@2.0.0` and `RequirementsBaseline@1.0.0`. The previous ChangeSet contract v1.0.0 remains for existing pilot consumers; new construction skills use ChangeSet v1.1.0 with distinct implementation and verification states.

See `contracts/CONTRACTS_OVERVIEW.md`.

## Validate

```bash
python validation/validate_ecosystem.py
```

The validator covers required files, relative links, JSON parsing, JSON Schema meta-validation, positive examples and negative rejection cases. It does not prove operational skill quality.

## v0.5.0 Runtime delivery

The executable Orchestrator Runtime technical preview is in `orchestrator-runtime/`. It provides a single-node Go service with a worker scheduler, dependency graph readiness, trusted skill registry, HTTP adapter dispatch, a durable append-only JSONL journal, process-restart recovery, retries, cancellation and a payload-redacted `WorkflowRun@2.0.0` API response. See `orchestrator-runtime/README.md` and `docs/PACKAGE_QA_REPORT-v0.5.0.md`.

## Important limitations

- The runtime does not convert Markdown skill packages into executable processes. Each approved specialist skill version needs a trusted HTTP adapter/gateway. No real adapter is connected in this release; all 13 registry entries remain disabled, `draft` and `not_assessed`.
- Runtime persistence is local, single-process JSONL with `fsync`; it is not a distributed scheduler or PostgreSQL-backed service. Distributed locking, multi-node failover, backup automation, compaction and retention enforcement remain future work.
- Runtime delivery is at-least-once after uncertain failures. Adapter-side durable idempotency is required. The preview does not provide an identity-bound approval service, RBAC, tenant isolation, QG execution or production deployment authorization.
- The foundational pilot set remains in the inventory; System Requirements Engineer has since been upgraded to v0.2.0 in the separate v0.6.0 workstream, but its behavioral evaluation remains NOT ASSESSED. The two other foundational pilots remain unchanged. All 13 specialist skills still require their own evidence-based evaluation and approval before registry activation.
- Profiles are declared as design targets; only Profiles tested in an approved evaluation should be reported as operationally supported.
- The governing standard remains `Proposed — For Adoption`; an adoption dossier is prepared, but formal approval and effective date are pending.

## Ecosystem v0.3.0 — six additional skill drafts

Adds `ux-ui-design-engineer`, `system-integration-engineer`, `quality-engineering`, `security-engineering`, `platform-delivery-engineering`, and `observability-operations-engineering`. The ecosystem now contains 13 specialist skill folders (3 foundational pilots + 10 expansion skills); the Orchestrator remains separate. All six additions are `Draft — Not Approved` and `NOT ASSESSED` for operational behavior. See `docs/SKL-STD-001-v1.2.0-APPLICATION-MATRIX-v0.3.0.md`.

## Current inventory

The ecosystem contains 13 specialist skill packages (3 foundational pilots + 10 expansion skills) and one separate Orchestration / Workflow skill. The latter coordinates the specialists but is not counted as a specialist owner.

## v0.4.0 — Orchestrator skill package

Added `software-construction-orchestrator` as a separate `Orchestration / Workflow` package. It coordinates the 13 specialist skills without becoming a fourteenth specialist owner. It includes orchestration-specific contracts, scheduling and state models, permission/recovery policies, acceptance scenarios and an evaluation plan. The skill package remains separate from its executable runtime. See `skills/software-construction-orchestrator/` and `orchestration/SOFTWARE_CONSTRUCTION_ORCHESTRATOR_SPEC.md`.

## v0.5.0 — Executable Orchestrator Runtime technical preview

Added `orchestrator-runtime/` v0.1.0 with an authenticated HTTP API, durable append-only event journal, local multi-worker scheduler, DAG readiness, write-set conflict avoidance, trusted skill registry, HTTP skill adapter dispatch, bounded retry, cancellation and process-restart recovery. The default registry lists all 13 specialist skills but leaves them `draft`, `not_assessed`, disabled and without adapter endpoints. The runtime does not directly execute Markdown skill packages; real execution requires approved skill adapters. This is a single-node technical preview, not a distributed or production-approved engine.

## Standard adoption status

`SKL-STD-001 v1.2.0` is maintained as a versioned `Published — Engineering Reference` for constructing and changing skills. Its publication does not approve a skill, certify Runtime capability, enable a Registry entry or authorize production deployment. Skill Quality Assessment and Runtime Capability Assessment remain separate decisions.

## Governance update — v0.5.1

This patch consolidates the ecosystem's selected adoption decisions for `SKL-STD-001 v1.2.0`. See `governance/SKL-STD-001-v1.2.0-ADOPTION-ANSWER-BOOK-v1.0.1.md` and `governance/G4-FINALIZATION-INDEX.md`. The standard remains `Proposed — For Adoption`; independent review, pilot completion and formal approval are still pending.

## v0.6.0 — System Requirements Engineer upgrade

Upgraded the foundational `system-requirements-engineer` package to v0.2.0 across three phases: (1) elicitation, analysis, measurable NFRs and prioritized decision support; (2) stronger Requirement and RequirementsBaseline contracts, candidate Context Profiles, evidence governance and baseline change lifecycle; and (3) expanded acceptance scenarios, expected-output assertions and an evaluation plan/rubric. The skill remains Draft / NOT ASSESSED and disabled. See `docs/SKL-STD-001-v1.2.0-APPLICATION-MATRIX-system-requirements-engineer-v0.2.0.md` and `docs/PACKAGE_QA_REPORT-v0.6.0.md`.

## v0.6.1 — Domain Modeling Engineer upgrade

Upgraded `domain-modeling-engineer` from v0.1.0 to v0.2.0 using the supplied DDD study and EventStorming guide. Added strategic/tactical DDD references, context profiles, expanded rule metadata, source/evidence governance, security controls, output/handoff templates, acceptance and negative scenarios, and an evaluation plan/rubric. The registry entry is pinned to v0.2.0 but intentionally remains `draft`, `not_assessed`, disabled and without an adapter endpoint. See `docs/SKL-STD-001-v1.2.0-APPLICATION-MATRIX-domain-modeling-engineer-v0.2.0.md`.
