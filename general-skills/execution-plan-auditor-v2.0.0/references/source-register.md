# Source Register

| Source ID | Source | Version/date | Type / authority | Application |
|---|---|---|---|---|
| EPA-SRC-001 | `execution-plan-engineering-v3.2.0` package, `execution-plan-engineering/SKILL.md`, manifest schema, handoff schema and validators | 3.2.0; manifest 1.1.0; handoff 2.1.0; risk matrix 1.0.0 | Target skill and contract source | Plan inputs, ownership boundaries, PG0–PG8, manifest compatibility and validator procedure |
| EPA-SRC-002 | `SKL-STD-001-v1.2.0.md` | v1.2.0 | Skill development standard; the supplied document's stated governance status applies | Archetype, ownership, criteria catalog, evidence, output, profiles, package structure, security, evaluation and gates |
| EPA-SRC-003 | `RELEASE-QUALIFICATION-REPORT.md` in planner package | v3.2.0 release report dated 2026-12-25 | Qualification evidence for the target planner package | Understand planner qualification scope and limitations; not proof of auditor qualification |

## Source handling notes

- Exact source artifacts and versions must be recorded in each actual audit run; this register identifies design inputs for this skill package only.
- If planner v3.2.0 files are unavailable to the auditor at runtime, do not claim that its schema or validator was executed.
- The skill standard informs package design but is not a certificate of this skill's conformance or approval.
- No external standard or legal requirement is silently added as a binding rule by this catalog.

## v2.0.0 internal governance sources

- `profiles/profile-policy.json` — authoritative profile-mandatory matrix and readiness policy.
- `references/gate-criteria-map.json` — required criterion mapping for PG0–PG8 evidence.
- `contracts/plan-audit-report.schema.json` — structured output contract v2.0.0.
- `evaluation/scenario-matrix.json` — 56 behavioral test specifications; this is a test registry, not proof of execution.
