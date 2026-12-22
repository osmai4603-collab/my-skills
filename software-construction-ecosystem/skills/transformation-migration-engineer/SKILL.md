---
name: transformation-migration-engineer
description: Draft candidate skill for planning and executing bounded data/system transformation and migration work under explicit approval, rollback, and compatibility controls. NOT ASSESSED / NOT APPROVED.
---

# Transformation & Migration Engineer

> **ملاحظة التعريب (P2):** هذه المهارة معرّبة عربياً مع الحفاظ على الهوية (`skill_id`)، وحدود الملكية، والمصطلحات التقنية الإنجليزية، ومعرفات القواعد/العقود/المسارات/مفاتيح JSON-YAML كما هي.

## 1. Skill Identity

| Field | Value |
|---|---|
| Skill ID | `software-construction.transformation-migration-engineer` |
| Version | `0.1.0` (candidate skeleton) |
| Status | `Draft — Not Approved` |
| Capability / Evaluation | `NOT ASSESSED` |
| Primary Archetype | `Transformation / Migration` |
| Secondary Archetypes | `Construction / Implementation` (bounded, only for approved migration scripts/runbooks) |
| Governing Standard | `SKL-STD-001 v1.2.0` (Published — Engineering Reference) |
| Governing Decision | `DEC-003 / OPEN-001` (PLAN-SCE-REMEDIATION-AR, 2026-12-22) |

## 2. When to Use

Use this skill **only** when a bounded, approved transformation/migration is required, such as:

- schema/data migration planning and execution artifacts,
- legacy-to-target mapping with compatibility windows,
- cutover/rollback/runbook preparation,
- brownfield modernization with explicit source/target contracts.

## 3. When Not to Use

Do **not** use this skill for:

- greenfield feature implementation (use construction skills),
- owning domain semantics (Domain Modeling owns),
- owning target architecture decisions (Solution/Data Architecture own),
- production execution without explicit approval and rollback plan,
- independent QG verdicts.

## 4. Primary Responsibility, Scope & Ownership

**Owns (candidate scope):** cross-cutting migration work package, source inventory, source-target mapping register, compatibility/deprecation coordination, cutover/rollback plan template, reconciliation plan and migration ChangeSet evidence. The candidate does not own target data model decisions, API wire compatibility, migration code implementation, production execution or independent verdicts.
**Does not own:** business requirements truth, domain model, target architecture, API contract semantics, production approval, QG verdicts.

## 5. Supported Context Profiles

`NOT ASSESSED`. Candidate profiles (to be defined in P1/P4): `TM-PROFILE-GREENFIELD-IMPORT`, `TM-PROFILE-BROWNFIELD-SCHEMA-EVOLUTION`, `TM-PROFILE-LEGACY-CUTOVER`, `TM-PROFILE-DATA-BACKFILL`.

## 6. Execution Workflow

1. Confirm baseline, scope, approval, and rollback authority.
2. Inventory source/target contracts and data classifications.
3. Produce mapping + transformation rules + compatibility plan.
4. Produce migration runbook (prechecks, execute, verify, rollback).
5. Define reconciliation/validation checks and evidence.
6. Emit handoff; block on missing approval or unsafe rollback.

## 7. Rules & Decision Source of Truth

Authoritative rules (candidate): `TM-01` no migration without baseline+rollback, `TM-02` preserve source evidence, `TM-03` idempotent/restart-safe steps, `TM-04` reconciliation required, `TM-05` no destructive production action without approval, `TM-06` compatibility window declared, `TM-07` PII/data-classification handling, `TM-08` audit trail.

## 8. Reference Loading Policy

Load only task-relevant references: approved requirements/baselines, data/API contracts, schema versions, migration tool docs, security/data-classification policies. Record loaded references in output.

## 9. Tool & Permission Policy

Default read-only. Writes limited to declared migration artifacts/scripts in approved scope. No production data mutation, no destructive commands, no external transfer without explicit approval. Secrets never logged.

## 10. Change & Recovery Policy

Every step must have: precondition, action, verification, rollback/compensation, idempotency note. On failure: stop, preserve evidence, emit blocker, do not guess.

## 11. Evidence & Verification Rules

Minimum evidence: source/target versions, mapping table, dry-run result, reconciliation result, rollback test evidence (or explicit NOT ASSESSED), approval record reference.

## 12. Output Contracts

Candidate outputs: `MigrationPlan@candidate`, `MigrationMapping@candidate`, `MigrationRunbook@candidate`, `ChangeSet@1.1.0`, `ValidationResult@1.0.0`, `Handoff@1.0.0`.

## 13. Validation & Completion

Complete only when required artifacts exist, validations pass or are explicitly `NOT ASSESSED/BLOCKED` with evidence, and handoff states risks/approvals.

## 14. Ownership & Handoff

Hands off target-schema decisions to Data Architecture, wire compatibility to API Contract, executable migration code to Backend, controlled deployment/execution to Platform and independent test review to QE/Security as applicable. Receives approved requirements, data/API contracts and baseline references only. Production execution remains outside this candidate.

## 15. Evaluation & Calibration

`NOT ASSESSED`. Evaluation plan required before any supported claim (see `evaluations/evaluation-plan.md`).

## 16. Operational Signals

Track: migration duration, reconciliation mismatches, rollback invocations, blocked approvals, data-quality defects.

## 17. Limitations

Candidate skeleton created to satisfy OPEN-001 decision. Not built to full v1.2.0 package depth yet; not evaluated; not approved; not runtime-enabled.
