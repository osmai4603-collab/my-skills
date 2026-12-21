# Implementation Roadmap — Software Construction Ecosystem

**Document ID:** `SCE-ROADMAP-001` · **Version:** `0.5.0` · **Status:** Proposed

## Phase 1 — Universal Skill Standard

- Baseline now: supplied `SKL-STD-001 v1.2.0` copied verbatim into `standards/`.
- Status: standard is `Proposed — For Adoption`, not formally approved/effective.
- Exit: assign Governance Owner, resolve approval and policy decisions, formally adopt.

## Phase 2 — Ecosystem Architecture and Contracts

- Existing baseline updated for v1.2.0.
- New specialist artifact contracts and Profile Resolution/ChangeSet v1.1 added.
- Exit: approve IDs, namespaces, compatibility, schema ownership and shared Profile policy.

## Phase 3 — Foundational pilot skills

- `system-requirements-engineer`
- `domain-modeling-engineer`
- `solution-architecture-engineer`

The three are intentionally not modified or selected in this workstream; validate them separately as requested. Their conformance to v1.2.0 has not been established.

## Phase 4 — Data and API design skills (this release)

- `data-architecture-engineer` — Design / Specification.
- `api-integration-contract-engineer` — Design / Specification; Authoring is secondary only for contract artifacts.
- Exit: schema validation, semantic design review, real project scenarios, security review, independent evaluation and integration handoffs.

## Phase 5 — Backend and Frontend construction skills (this release)

- `backend-construction-engineer` — Construction / Implementation.
- `frontend-construction-engineer` — Construction / Implementation.
- Exit: greenfield and brownfield change trials, workspace baseline protection, ChangeSet validation, build/test evidence, permission and recovery tests, independent review.

## Phase 6 — Cross-skill integration proof

Run Data Architecture + API Contracts → Backend + Frontend on one bounded vertical slice. Validate requirement/domain/design traceability, API/Data contract consistency, implementation artifacts, tests, errors and handoffs. Record actual results, not assumed results.

## Phase 7 — Specialist and Orchestrator package completion

The package-level inventory is now complete: the six v0.3.0 additions brought the ecosystem to 13 specialist skills, and v0.4.0 added the separate `software-construction-orchestrator` coordination skill. This phase is complete at the package/specification level only. Independent skill behavior evaluation and live project integration remain pending.

## Phase exit discipline

A phase is complete only when artifacts exist, required tests have run, evidence is recorded, independent review has occurred and unresolved dependencies are explicitly accepted. Document existence or schema validity alone is not operational completion.

## v0.3.0 — Six remaining specialist skill drafts

1. UX/UI Design Engineer
2. System Integration Engineer
3. Quality Engineering
4. Security Engineering
5. Platform Delivery Engineering
6. Observability & Operations Engineering

This completes the current 13-skill specialist inventory at the package/specification level only. The separate `software-construction-orchestrator` remains a coordination layer. Next phases: package QA; independent review; isolated skill behavior evaluation; Profile compatibility tests; cross-skill handoff integration; governance approval; only then consider release promotion.

## v0.4.0 — Orchestrator skill package

- Add `software-construction-orchestrator` as a separate `Orchestration / Workflow` package, not a fourteenth specialist skill.
- Add local contracts for `OrchestrationPlan`, `WorkflowRun` and `SkillRegistryEntry`.
- Formalize graph dependencies, readiness, safe parallelism, Handoff lifecycle, status aggregation, retry/recovery and QG routing boundaries.
- Runtime implementation, real-project behavioral evaluation, security review and governance approval remain future work.

## Phase 8 — Orchestrator Runtime technical preview (v0.5.0)

- Deliver the separate Go Runtime with durable local event journal, worker pool, DAG gating, write-set conflict control, HTTP adapter protocol, bounded retry and restart recovery.
- Keep all specialist registry entries disabled and not assessed until each skill passes its independent evaluation and approval.
- Exit: adapter integrations with real specialist skill execution environments; failure-injection, security review, idempotency, restart and multi-skill acceptance evidence; then architecture decision for PostgreSQL and distributed workers.

## Phase 9 — Standard adoption and governance

- Complete the adoption record for SKL-STD-001 v1.2.0.
- Assign Governance Owner and Release Approver, resolve §40.3 policies, approve exact source version and set effective date.
- Conduct skill-by-skill conformance assessments; adoption does not automatically certify existing packages.
