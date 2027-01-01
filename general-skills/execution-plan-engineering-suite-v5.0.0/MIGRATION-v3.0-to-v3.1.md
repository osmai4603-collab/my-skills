# Migration Guide — v3.0.0 to v3.1.0

## 1. Release contents

Version 3.1.0 preserves the two-skill responsibility split and adds strict contract enforcement, evidence-backed planning gates, evidence-aware task completion, a cross-skill handoff validator, and a calibrated risk matrix.

| Contract/component | v3.0.0 | v3.1.0 |
|---|---|---|
| Skill bundle | 3.0.0 | 3.1.0 |
| Plan manifest | 1.0.0 | 1.1.0 |
| Handoff | 2.0.0 | 2.1.0 |
| Plan schema enforcement | Custom checks only | JSON Schema Draft 2020-12 + semantic checks |
| Planning gates in manifest | Markdown only | Structured `planning_readiness_gates` |
| Plan evidence | Task-level free-form refs | Structured `evidence_registry` with artifact checks |
| Handoff validation | No dedicated validator | Schema + plan alignment + evidence validator |
| Risk assessment | General factor guidance | Shared weighted matrix, explicit hard triggers, upward-only override with rationale, and risk-level control gates |

## 2. Required dependency

Install the supported JSON Schema validator:

```bash
python3 -m pip install -r execution-plan-engineering/requirements.txt
```

Python 3.10 or later is required.

## 3. Migrate a plan manifest

Use a separate destination so the existing approved plan remains untouched:

```bash
python3 execution-plan-engineering/validation/migrate_manifest.py \
  path/to/execution-plan-v1.0.json \
  path/to/execution-plan-v1.1.json
```

The migration tool validates the source against the retained v1.0.0 schema, copies existing fields, updates `schema_version` to `1.1.0`, creates PG0–PG8 with `NOT_RUN`, and creates an empty `evidence_registry`. Existing risk objects are normalized to `UNASSESSED/UNKNOWN`, their complete original objects are preserved verbatim under `legacy_source_record`, and their hard-escalation applicability remains `null` until a reviewer reassesses them. The migration never guesses factor scores, trigger applicability, evidence, or authorization.

**The migration does not mark gates as passed, invent evidence, alter task/requirement states, or grant baseline approval.** A former `BASELINED` plan will intentionally fail the v1.1 baseline check until all nine gates are reassessed and supported by current local evidence. Do not use `--force` unless the destination has been backed up.

## 4. Update the plan structure

Add or complete:

- `planning_readiness_gates`: exactly one record for PG0 through PG8.
- `evidence_registry`: unique evidence records with a relative `locator`, creation timestamp, producer, status/result, and traceability IDs.
- Structured risk records using the six canonical factors, calculated `weighted_score`, validator-derived `level`, and explicit `hard_escalation_triggers`. Reassess every migrated `UNASSESSED` risk before baseline; the validator blocks baseline while any risk remains unassessed.
- `completion_evidence_refs` on every task marked `DONE`, pointing to evidence IDs in the plan registry.

For every `CURRENT` record of type `FILE`, `COMMAND_OUTPUT`, or `TEST_REPORT`, the artifact must physically exist under the evidence root even when the recorded result is `FAIL` or `INCONCLUSIVE`. Do not use absolute paths, Windows drive paths, backslashes, `..`, or symlinks that resolve outside the root.

## 5. Update the inter-skill handoff

The old handoff contract 2.0.0 is not accepted as a v2.1 handoff. Recreate the handoff using `execution-plan-engineering/templates/handoff-contract.json`, including:

- `handoff_status` and `implementation_status`;
- complete G0–G8 records;
- a structured evidence array with artifact references;
- risk assessment using the canonical six factor names and `hard_escalation_triggers` (`[]` only after complete review; `null` only while unassessed);
- `risk_controls` appropriate to MEDIUM/HIGH/CRITICAL, including a verifiable authorization artifact for CRITICAL;
- actual parallel execution gate basis and evidence refs when claiming parallel execution passed;
- exact plan/task/phase/requirement/acceptance/wave references.

Validate it against the authoritative plan:

```bash
python3 execution-plan-engineering/validation/validate_handoff.py \
  path/to/handoff.json \
  --plan path/to/execution-plan.json \
  --evidence-root <project-root>
```

`READY_FOR_REVIEW` is not equivalent to task `DONE`; the plan owner remains responsible for the final closure decision.

## 6. Validator commands

```bash
python3 execution-plan-engineering/validation/validate_plan.py path/to/execution-plan.json
python3 execution-plan-engineering/validation/validate_plan.py path/to/execution-plan.json --require-baseline --evidence-root <project-root>
python3 execution-plan-engineering/validation/validate_bundle.py
python3 -m unittest discover -s execution-plan-engineering/validation -p 'test_*.py' -v
```

## 7. Compatibility and rollback

- The v1.0.0 schema is retained at `templates/legacy/execution-plan-v1.0.0.schema.json` for inspection and migration source validation.
- v1.0.0 manifests can be inspected but cannot pass baseline qualification in v3.1.0.
- Keep a copy of the original manifest and 2.0.0 handoff before migration. Do not overwrite historical evidence.
- If v3.1.0 validation fails, retain the original source and treat the migrated plan as `REPLANNING` or `READY_WITH_OPEN_ITEMS` until reviewed; do not force `BASELINED` by removing gates or evidence requirements.
