from __future__ import annotations

import copy
import json
import tempfile
import unittest
from pathlib import Path

from migrate_manifest import migrate
from validate_plan import PlanValidator, validate_manifest_schema

FIXTURE = Path(__file__).parent / "fixtures" / "valid-minimal-plan.json"


class ManifestMigrationTests(unittest.TestCase):
    def test_migration_adds_unassessed_gates_without_claiming_qualification(self):
        data = json.loads(FIXTURE.read_text(encoding="utf-8"))
        data["schema_version"] = "1.0.0"
        data["tasks"] = data.pop("work_packages")
        data.pop("planning_readiness_gates", None)
        data.pop("evidence_registry", None)
        migrated = migrate(data)
        self.assertEqual(migrated["schema_version"], "2.0.0")
        self.assertEqual(len(migrated["planning_readiness_gates"]), 9)
        self.assertTrue(all(gate["status"] == "NOT_RUN" for gate in migrated["planning_readiness_gates"]))
        self.assertEqual(migrated["evidence_registry"], [])
        self.assertEqual(migrated["work_packages"][0]["work_package_id"], "P1-01")

    def test_migration_preserves_legacy_risks_without_claiming_assessment(self):
        data = json.loads(FIXTURE.read_text(encoding="utf-8"))
        data["schema_version"] = "1.0.0"
        data.pop("planning_readiness_gates", None)
        data.pop("evidence_registry", None)
        data["risks"] = [{"name": "Financial risk", "description": "Possible financial posting issue", "owner": "Reviewer"}]
        migrated = migrate(data)
        self.assertEqual(len(migrated["risks"]), 1)
        risk = migrated["risks"][0]
        self.assertEqual(risk["assessment_status"], "UNASSESSED")
        self.assertEqual(risk["hard_escalation_triggers"], None)
        self.assertEqual(risk["level"], "UNKNOWN")
        self.assertEqual(risk["legacy_source_record"], data["risks"][0])
        bundle_root = Path(__file__).resolve().parents[1]
        self.assertEqual(validate_manifest_schema(migrated, bundle_root), [])
        baseline_errors, _ = PlanValidator(migrated, require_baseline=True).validate()
        self.assertTrue(any("is UNASSESSED" in error for error in baseline_errors))

    def test_migration_refuses_non_legacy_schema(self):
        data = json.loads(FIXTURE.read_text(encoding="utf-8"))
        with self.assertRaises(ValueError):
            migrate(data)


if __name__ == "__main__":
    unittest.main()
