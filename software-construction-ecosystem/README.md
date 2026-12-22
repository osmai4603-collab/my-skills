# Software Construction Skills Ecosystem

- **Ecosystem version:** `0.8.0`
- **Release status:** `Expanded Draft — Not Approved`
- **Release date:** `2026-12-22`
- **Skill construction reference:** `SKL-STD-001 v1.2.0` — `Published — Engineering Reference`

## Purpose

A modular, contract-oriented ecosystem for designing, constructing, integrating, validating and preparing software systems. It separates specialist artifact ownership from orchestration and from independent quality-gate verdicts. It complements rather than replaces the seven `software-levels` audit skills.

## Inventory and lifecycle truth

The package contains **13 baseline specialist skill packages**, one separate Orchestrator skill, and one **Transformation & Migration candidate skeleton**. The candidate is deliberately excluded from the operational baseline and Runtime registry until its ownership boundaries, contracts and independent evaluation are complete.

| Component | Count | Current state |
|---|---:|---|
| Baseline specialist skills | 13 | Present; `Draft` / `NOT ASSESSED`; not enabled in Runtime |
| Orchestrator coordination skill | 1 | Separate layer; `NOT ASSESSED` |
| Transformation & Migration candidate | 1 | Candidate skeleton; not in registry; not supported |
| Executable Orchestrator Runtime | 1 | Go technical preview `0.1.2`; not production-approved |

The 13 baseline specialist skills are:

| Skill | Primary archetype | Package version | Current capability status |
|---|---|---:|---|
| `system-requirements-engineer` | Design / Specification | `0.2.0` | Draft / NOT ASSESSED |
| `domain-modeling-engineer` | Design / Specification | `0.2.0` | Draft / NOT ASSESSED |
| `solution-architecture-engineer` | Design / Specification | `0.2.0` | Draft / NOT ASSESSED; legacy ID preserved |
| `data-architecture-engineer` | Design / Specification | `0.1.0` | Draft / NOT ASSESSED |
| `api-integration-contract-engineer` | Design / Specification | `0.1.0` | Draft / NOT ASSESSED |
| `ux-ui-design-engineer` | Design / Specification | `0.1.0` | Draft / NOT ASSESSED |
| `backend-construction-engineer` | Construction / Implementation | `0.1.0` | Draft / NOT ASSESSED |
| `frontend-construction-engineer` | Construction / Implementation | `0.1.0` | Draft / NOT ASSESSED |
| `system-integration-engineer` | Construction / Implementation | `0.1.0` | Draft / NOT ASSESSED |
| `quality-engineering` | Construction / Implementation | `0.1.0` | Draft / NOT ASSESSED |
| `security-engineering` | Design / Specification | `0.1.0` | Draft / NOT ASSESSED |
| `platform-delivery-engineering` | Construction / Implementation | `0.1.0` | Draft / NOT ASSESSED |
| `observability-operations-engineering` | Construction / Implementation | `0.1.0` | Draft / NOT ASSESSED |

The Registry remains limited to the 13 baseline specialist packages. All entries are disabled and marked `draft` / `not_assessed`; package presence must never be interpreted as evidence of operational capability.

## Architecture and governance

- `architecture/SOFTWARE_CONSTRUCTION_SKILLS_ARCHITECTURE.md` — system architecture and specialist ownership.
- `architecture/SKILL_OWNERSHIP_AND_BOUNDARY_MATRIX.md` — artifact boundaries and cross-skill handoffs.
- `architecture/ARCHITECTURE_DECISIONS.md` — recorded architecture decisions.
- `governance/STANDARD-REFERENCE-POLICY.md` — current policy for the skill construction reference.
- `standards/SKL-STD-001-v1.2.0.md` — reusable engineering reference for building, changing and improving skills.

`SKL-STD-001 v1.2.0` is **only an Engineering Reference**. It is not an ecosystem approval, skill certification, Runtime acceptance, release approval or production authorization. There is no required adoption/effective-date ceremony for using this reference. Historical adoption and simulation records remain historical records only. Each skill, Profile, integration and Runtime capability must be evaluated independently before any supported/approved claim.

## Contracts and Context Profiles

Machine-readable schemas use JSON Schema Draft 2020-12. Contract versions are independent of skill package versions. `ContextProfile@1.0.0` is retained unchanged for legacy consumers. `ContextProfile@2.0.0` is the canonical schema for current Profile records; it uses normalized dimensions, strict shape validation and explicit ownership, compatibility, composition and assessment fields. `ProfileResolutionRecord` records the deterministic result of a selection and is not evidence that a Profile is supported.

See `contracts/CONTRACTS_OVERVIEW.md` and `contracts/profile-compatibility-matrix.md`. All 110 local Profile definitions remain `draft` / `not_assessed`; the resolver is fail-closed and will not treat them as operationally supported.

## Evaluation and qualification status

The Gold Dataset contains **126 structured synthetic scenario specifications** (14 evaluation roles × 9 risk/behavior classes). v0.8.0 adds a frozen-case queue, adapter protocol, evidence records and a two-evaluator scoring tool. Preflight passes for all 126 cases, but the actual skill executions are currently `BLOCKED_NO_ADAPTER` because no trusted model/agent gateway is connected. The source cases remain `NOT_RUN`; all 14 roles remain `NOT_ASSESSED`.

All 110 local Context Profiles pass static schema/identity/source/owner consistency and are exercised through 105 singleton plus 5,460 pairwise fail-closed resolver tests. This is not semantic approval. The owner-review queue contains 85 P0, 17 P1 and 8 P2 entries; no Profile is operationally supported.

## Orchestrator Runtime

`orchestrator-runtime/` contains a single-process Go technical preview with plan/run APIs, DAG readiness, bounded worker dispatch, a trusted registry, append-only local journal, retry/cancellation and restart recovery. v0.8.0 adds strict cancellation-body handling and Bearer-scheme parsing tests, plus a fixture-only three-stage handoff test. It does not execute Markdown skills directly: each enabled skill version needs a separately trusted adapter. Runtime delivery is at-least-once; adapters must provide durable idempotency.

Safe defaults in `0.1.2` bind to loopback only. Binding to a non-loopback interface requires explicit opt-in. The HTTP preview still lacks a built-in human approval/identity service, RBAC, tenant isolation, distributed persistence, telemetry stack, automated backup/retention/compaction and production security review. Do not expose it directly to the public Internet or use it for production changes.

## Validation

Run from the extracted package root:

```bash
python3 -m pip install -r validation/requirements-dev.txt
python3 validation/test_runner.py
(cd orchestrator-runtime && go test ./...)
(cd orchestrator-runtime && go test -race ./...)
(cd orchestrator-runtime && go vet ./...)
```

The unified runner invokes the structural/schema/link validator and the Python validation suite using the active interpreter. The coverage manifest documents required suites and confirms that no external plan file or hard-coded virtual-environment path is required.

Current package-level validation evidence is recorded in `docs/PACKAGE_QA_REPORT-v0.8.0.md`. Qualification status is in `qualification/QUALIFICATION_STATUS-v0.8.0.md`. See `qualification/README.md` for the Gold adapter and evaluator protocol, and `qualification/profile-owner-review-guide.md` for the 110-Profile review queue. These checks prove only the paths covered by the tests; they do not prove behavioral skill quality, universal Profile support, security completeness or production readiness.

## Release decision

**Use for:** architecture/document development, contract and Profile development, local Runtime testing, and plan-only orchestration experiments in an isolated environment.

**Do not use for:** activating skills without independent evaluation and trusted adapters, asserting that the ecosystem can autonomously deliver a complete real application, production deployment/migration, or production orchestration.

See `docs/REMEDIATION_REPORT-v0.8.0.md` for changes since v0.7.0. No 10/10 readiness claim is made.
