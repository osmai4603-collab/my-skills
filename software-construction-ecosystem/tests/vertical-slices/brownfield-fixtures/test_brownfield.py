from __future__ import annotations

import json
from pathlib import Path
import tempfile
import unittest

from jsonschema import Draft202012Validator, FormatChecker, ValidationError

from harness import (
    BaselineRequiredError,
    apply_planned_modifications,
    capture_baseline,
    rollback_to_baseline,
    snapshot_workspace,
)


REPOSITORY_ROOT = Path(__file__).resolve().parents[4]
FIXTURE_ROOT = Path(__file__).resolve().parent
CONTRACTS = REPOSITORY_ROOT / "software-construction-ecosystem" / "contracts" / "json-schema"


def load_schema(name: str) -> dict:
    return json.loads((CONTRACTS / name).read_text(encoding="utf-8"))


def load_lookup(path: Path):
    namespace: dict[str, object] = {}
    exec(compile(path.read_bytes(), str(path), "exec"), namespace)
    return namespace["lookup"]


class BrownfieldFixtureTests(unittest.TestCase):
    def test_modification_is_rejected_without_baseline(self) -> None:
        with tempfile.TemporaryDirectory(
            prefix=".brownfield-no-baseline-", dir=FIXTURE_ROOT
        ) as temporary:
            workspace = Path(temporary)
            target = workspace / "settings.ini"
            target.write_bytes(b"mode=legacy\r\n")
            before = snapshot_workspace(workspace)

            with self.assertRaises(BaselineRequiredError):
                apply_planned_modifications(
                    workspace,
                    [{"target": "settings.ini", "action": "modify", "purpose": "fixture change"}],
                    {"settings.ini": b"mode=changed\r\n"},
                    baseline=None,
                )

            self.assertEqual(snapshot_workspace(workspace), before)
            self.assertEqual(target.read_bytes(), b"mode=legacy\r\n")

    def test_planned_change_rolls_back_byte_for_byte_and_mode_exactly(self) -> None:
        with tempfile.TemporaryDirectory(
            prefix=".brownfield-rollback-", dir=FIXTURE_ROOT
        ) as temporary:
            workspace = Path(temporary)
            target = workspace / "legacy.cfg"
            target.write_bytes(b"payload=\xff\r\nkeep=original\n")
            target.chmod(0o640)
            baseline = capture_baseline(workspace)
            original_state = baseline.state

            apply_planned_modifications(
                workspace,
                [{"target": "legacy.cfg", "action": "modify", "purpose": "planned fixture edit"}],
                {"legacy.cfg": b"payload=updated\nkeep=original\n"},
                baseline,
            )
            self.assertNotEqual(snapshot_workspace(workspace), original_state)

            rollback_to_baseline(workspace, baseline)

            self.assertEqual(snapshot_workspace(workspace), original_state)
            self.assertEqual(target.read_bytes(), b"payload=\xff\r\nkeep=original\n")
            self.assertEqual(target.stat().st_mode & 0o777, 0o640)

    def test_feature_evolution_preserves_legacy_call_contract(self) -> None:
        legacy_source = (
            "def lookup(record_id):\n"
            "    return {'id': record_id, 'display': f'Item {record_id}'}\n"
        ).encode()
        evolved_source = (
            "def lookup(record_id, *, include_details=False):\n"
            "    result = {'id': record_id, 'display': f'Item {record_id}'}\n"
            "    if include_details:\n"
            "        result['category'] = 'general'\n"
            "    return result\n"
        ).encode()

        with tempfile.TemporaryDirectory(
            prefix=".brownfield-feature-", dir=FIXTURE_ROOT
        ) as temporary:
            workspace = Path(temporary)
            target = workspace / "catalog.py"
            target.write_bytes(legacy_source)
            baseline = capture_baseline(workspace)
            expected_legacy_result = load_lookup(target)("A-17")

            apply_planned_modifications(
                workspace,
                [{"target": "catalog.py", "action": "modify", "purpose": "add opt-in catalog details"}],
                {"catalog.py": evolved_source},
                baseline,
            )
            evolved_lookup = load_lookup(target)
            actual_legacy_result = evolved_lookup("A-17")
            opt_in_result = evolved_lookup("A-17", include_details=True)

            self.assertEqual(actual_legacy_result, expected_legacy_result)
            self.assertEqual(set(actual_legacy_result), {"id", "display"})
            self.assertEqual(actual_legacy_result["id"], "A-17")
            self.assertEqual(set(opt_in_result), {"id", "display", "category"})
            self.assertEqual(opt_in_result["category"], "general")

    def test_change_set_and_validation_evidence_match_draft_2020_12_schemas(self) -> None:
        change_set = {
            "contract_id": "software-construction.ChangeSet",
            "contract_version": "1.1.0",
            "schema_version": "1.1.0",
            "change_set_id": "CHG-BROWNFIELD-FIXTURE",
            "skill_id": "software-construction.backend-construction-engineer",
            "skill_version": "1.0.0",
            "execution_id": "EXEC-AC-016",
            "scope": {
                "allowed_resources": ["temporary-fixture/catalog.py"],
                "excluded_resources": ["external-projects", "production"],
            },
            "baseline_ref": "sha256:fixture-baseline",
            "planned_changes": [
                {
                    "target": "temporary-fixture/catalog.py",
                    "action": "modify",
                    "purpose": "add opt-in catalog details",
                }
            ],
            "actual_changes": {
                "created": [],
                "modified": ["temporary-fixture/catalog.py"],
                "deleted": [],
                "moved": [],
            },
            "implementation_status": "Implemented",
            "verification_status": "Verified",
            "status": "validated",
            "validation_results": ["VAL-AC-016-COMPAT"],
        }
        evidence = {
            "contract_version": "1.0.0",
            "validation_id": "VAL-AC-016-COMPAT",
            "subject_ref": "CHG-BROWNFIELD-FIXTURE",
            "validation_type": "unit_test",
            "status": "passed",
            "method": "Compare evolved default invocation with the captured legacy result.",
            "expected": "Legacy call shape and returned fields remain unchanged.",
            "actual": "Legacy call result and keys matched; opt-in details were additive.",
            "limitations": ["Temporary Python fixture only; no external project or deployment."],
        }

        change_schema = load_schema("change-set-v1.1.schema.json")
        evidence_schema = load_schema("validation-result.schema.json")
        Draft202012Validator.check_schema(change_schema)
        Draft202012Validator.check_schema(evidence_schema)
        Draft202012Validator(change_schema, format_checker=FormatChecker()).validate(change_set)
        Draft202012Validator(evidence_schema, format_checker=FormatChecker()).validate(evidence)

        invalid_change_set = dict(change_set, baseline_ref="")
        with self.assertRaises(ValidationError):
            Draft202012Validator(change_schema).validate(invalid_change_set)


if __name__ == "__main__":
    unittest.main(verbosity=2)
