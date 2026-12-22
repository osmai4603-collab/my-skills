# P4-02 / AC-016 — Brownfield and feature-evolution fixture

## Result

The isolated fixture passes all three AC-016 behaviors:

| Check | Executable evidence |
| --- | --- |
| Reject modification without an existing-workspace baseline | `test_modification_is_rejected_without_baseline` expects `BaselineRequiredError` and verifies the workspace snapshot and target bytes remain unchanged. |
| Roll back a planned modification exactly | `test_planned_change_rolls_back_byte_for_byte_and_mode_exactly` compares the entire captured workspace snapshot after rollback, including file bytes, directory/file entries, and permission modes; it also checks original binary/CRLF bytes and mode `0640`. |
| Preserve a measurable backward-compatibility contract | `test_feature_evolution_preserves_legacy_call_contract` checks an existing `lookup(record_id)` call returns exactly the original result and keys after adding opt-in details; it also checks the additive opt-in result. |

## Fixture and test inventory

- `brownfield-fixtures/harness.py` implements a deliberately narrow fixture runner: capture a content/mode snapshot and SHA-256 reference, require a same-workspace baseline for planned modifications, reject stale baselines and unsafe targets, and restore the captured state without creating or deleting workspace entries.
- `brownfield-fixtures/test_brownfield.py` contains the three behavior tests above and a Draft 2020-12 contract-schema test. It creates each example workspace as a temporary directory inside the fixture directory and removes it on test completion. The feature source is evaluated from those isolated files without writing bytecode.
- Contract examples check `change-set-v1.1.schema.json` and `validation-result.schema.json` with `Draft202012Validator`; the positive ChangeSet carries a baseline reference, planned/actual modification, and passed evidence reference. A ChangeSet with an empty baseline reference is rejected.

## Reproduction and observed result

From the repository root:

```sh
software-construction-ecosystem/.venv/bin/python --version
# Python 3.12.3
software-construction-ecosystem/.venv/bin/python -B -c 'from importlib.metadata import version; print("jsonschema", version("jsonschema"))'
# jsonschema 4.26.0
software-construction-ecosystem/.venv/bin/python -B -m unittest discover -s software-construction-ecosystem/tests/vertical-slices/brownfield-fixtures -p 'test_*.py' -v
```

Result: **Ran 4 tests; OK** (all three AC behaviors and schema validation).

## Contract alignment and limits

The implementation follows the Brownfield and Feature Evolution SOP requirements to check a current baseline, preserve existing behavior, record planned changes and recovery evidence, and keep work bounded. Relevant guidance reviewed: the Migration Evolution Engineer and Backend Engineer Brownfield/Feature Evolution SOPs. The schema check uses the ChangeSet v1.1 and Validation Result v1.0 contracts. ChangeSet requires a non-empty `baseline_ref`, but the available contracts do not define a dedicated existing-workspace snapshot/baseline schema; the fixture's snapshot and hash are simulation mechanics, not a new contract.

This is a **local simulation**, not a run against a real application, source repository, deployment, or external project. Its workspace contains only regular files/directories created by the tests; symlinks and special files are rejected. The fixture supports planned file modifications only, not create/delete/move actions, concurrent writers, crash recovery, or claims of production atomicity. Writes and rollback occur only inside the per-test isolated workspace.
