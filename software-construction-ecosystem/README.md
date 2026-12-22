# Software Construction Skills Ecosystem

- **Ecosystem version:** `2.0.0`
- **Release status:** `Role-Based Reconstruction — Draft / Not Production Approved`
- **Release date:** `2026-12-22`
- **Skill construction reference:** `SKL-STD-001 v1.2.0` — `Published — Engineering Reference`

## Purpose

A modular, contract-oriented ecosystem for designing, constructing, integrating, validating and preparing software systems. It separates specialist artifact ownership from orchestration and from independent quality-gate verdicts. It complements rather than replaces the seven `software-levels` audit skills.

## Role-based ecosystem v2.0.0

The current architecture defines 16 role packages under `roles/<role-slug>/`,
each with a role manifest, skill index, SOPs, contracts, profiles, policies,
and tests. The legacy `skills/` packages remain for compatibility and are
mapped in [`skills/DEPRECATION_INDEX.md`](skills/DEPRECATION_INDEX.md).

The role reconstruction has completed P1 through P4 structural and
integration work. P3 runtime scope enforcement and P4 local vertical slices
remain separate from independent operational approval, QG verdict execution,
security review and production authorization. QG-1 through QG-7 remain
independently owned and `NOT ASSESSED`.

## Inventory and lifecycle truth

The role-based structure contains **16 role packages** (15 specialist roles
and one separate delivery-orchestration role). The **15 legacy `skills/`
packages** remain as a compatibility and historical-reference layer; their
mapping is recorded in [`skills/DEPRECATION_INDEX.md`](skills/DEPRECATION_INDEX.md).
The original flat skill registry and the new role registry are separate
runtime inputs.

| Component | Count | Current state |
|---|---:|---|
| Role packages | 16 | Present; all role manifests `Draft`; role registry disabled |
| Legacy skill packages | 15 | Retained for compatibility; no removal authorized |
| Flat registry entries | 13 | Legacy baseline specialist entries; `draft` / `not_assessed`, disabled |
| Role registry entries | 16 | Loaded by Runtime; `draft` and disabled by default |
| Executable Orchestrator Runtime | 1 | Go technical preview `0.1.2`; not production-approved |

The 13 legacy baseline specialist packages remain available for compatibility:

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

The flat skill registry remains limited to the 13 baseline specialist
packages. The separate role registry contains the 16 role identities. Both
registries are disabled/draft by default; package presence must never be
interpreted as evidence of operational capability.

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

The Gold Dataset contains **126 structured synthetic scenario specifications**
(14 evaluation roles × 9 risk/behavior classes). The v0.8.0 historical release
added a frozen-case queue, adapter protocol, evidence records and
two-evaluator scoring. Preflight passes for all 126 cases, but actual skill
executions remain `BLOCKED_NO_ADAPTER`: no trusted model/agent gateway is
connected. Source cases remain `NOT_RUN`; evaluated capabilities remain
`NOT_ASSESSED`.

All 110 local Context Profiles pass static schema/identity/source/owner consistency and are exercised through 105 singleton plus 5,460 pairwise fail-closed resolver tests. This is not semantic approval. The owner-review queue contains 85 P0, 17 P1 and 8 P2 entries; no Profile is operationally supported.

## Orchestrator Runtime

`orchestrator-runtime/` contains a single-process Go technical preview with
plan/run APIs, DAG readiness, bounded worker dispatch, trusted skill and role
registries, append-only local journal, retry/cancellation and restart
recovery. The v2.0.0 integration loads role manifests and enforces declared
`write_scope` boundaries and role-scope conflict serialization; role entries
remain disabled/draft by default. The Runtime does not execute Markdown skills
directly: each enabled skill version needs a separately trusted adapter.
Delivery is at-least-once; adapters must provide durable idempotency.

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

The v0.8.0 package validation evidence is recorded in
`docs/PACKAGE_QA_REPORT-v0.8.0.md`; qualification status is in
`qualification/QUALIFICATION_STATUS-v0.8.0.md`. See `qualification/README.md`
for the Gold adapter and evaluator protocol, and
`qualification/profile-owner-review-guide.md` for the 110-Profile review
queue. These checks prove only the paths covered by the tests; they do not
prove behavioral skill quality, universal Profile support, security
completeness or production readiness.

## Release decision

**Use for:** architecture/document development, contract and Profile development, local Runtime testing, and plan-only orchestration experiments in an isolated environment.

**Do not use for:** activating skills without independent evaluation and trusted adapters, asserting that the ecosystem can autonomously deliver a complete real application, production deployment/migration, or production orchestration.

See `docs/REMEDIATION_REPORT-v0.8.0.md` for changes since v0.7.0. No 10/10 readiness claim is made.
