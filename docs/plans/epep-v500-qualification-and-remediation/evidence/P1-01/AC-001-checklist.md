# P1-01 / AC-001 — Checklist (SKILL.md refactor)

## Scope (owned paths only)
- `general-skills/execution-plan-engineering-suite-v5.0.0/execution-plan-engineering/SKILL.md`
- `general-skills/execution-plan-engineering-suite-v5.0.0/execution-safety/SKILL.md`
- No schema/registry/validator code changed.

## Size reduction (measurable)
- execution-plan-engineering/SKILL.md: 713 -> 535 lines (-25.0%)
- execution-safety/SKILL.md: 657 -> 560 lines (-14.8%)
- Total: 1370 -> 1095 (-20.1%)
- Diff stat: 2 files changed, 139 insertions(+), 414 deletions(-)
- Evidence: `diff.stat.txt`, `diff.patch`, `structure-check.json`

## Mandatory rules / anchors preserved (present in HEAD and still present)
- Contract/compatibility anchors: `contract_registry`, `schema_version`, `supported_schema_versions`, `contract_compatibility`
- Validators/tools refs: `lifecycle_control.py`, `validate_plan.py`, `validate_handoff.py`, `validate_contracts.py`, `assess_plan_quality.py`, `validate_markdown_sync.py`
- Handoff/record refs: `handoff-contract.json`, `handoff-contract.schema.json`, `execution-record.schema.json`
- Risk reference (single source): `risk-assessment-matrix.md` (referenced by both skills; no second matrix invented)
- Gate/state anchors: G0-G8, `NOT_RUN|PASS|FAIL|BLOCKED|NOT_APPLICABLE|READY_FOR_REVIEW|DONE`
- Plan entity anchors: `REQ-`,`AC-`,`DEC-`,`OPEN-`,`RISK-`,`WAVE-`,`PLAN-`,`P1`,`SRC-`,`BASE-`,`GAP-`,`CR-`
- Risk/escalation anchors: `hard_escalation_triggers`, `CRITICAL/HIGH/MEDIUM/LOW/UNKNOWN/UNASSESSED`
- Structure: H2/H3 counts unchanged per file (planning 23/24, safety 34/22).

## Cross-reference / link integrity
- Relative Markdown links in both SKILL.md files: none found broken (0 broken). (`structure-check.json`)
- Existing references to templates/schemas/validation paths retained (see preserved anchors).

## What was condensed (no rule deletion intent)
- Planning SKILL: phases A-K prose compacted into dense rule bullets while keeping required outputs, gates, IDs, dependency/DAG rules, parallelism classification, risk handling, and baseline validation commands/sequence.
- Safety SKILL: gate/risk/ownership/parallelism/evidence/recovery/command-risk sections compacted; preserved all gate IDs, state machine values, 6 risk factors/weights/thresholds/escalation triggers, HIGH/CRITICAL controls, evidence integrity constraints, and handoff validation rule.

## Residual / follow-up (outside P1-01 scope)
- P1-02 must re-run local verification (unittest 151/151, behavioral 70/70, validate_bundle, validate_reproducibility) and refresh build/checksums per plan.
- Deliverable "ملفات مرجعية تكميلية منظمة": no new reference files added because P1-01 execution contract allow-list permits only the two SKILL.md paths; existing references remain organized under existing `templates/`, `validation/`, `contracts/`, `specifications/` paths.
