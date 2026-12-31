"""Integration checks for v4.2 revision, change-impact, migration and qualification tools."""
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
FIXTURE = HERE / "fixtures" / "valid-bundle"
OLD_FIXTURE = HERE / "fixtures" / "legacy-v4.1" / "valid-bundle"

class V420ToolTests(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="epe-v420-tools-"))
        self.bundle = self.tmp / "bundle"
        shutil.copytree(FIXTURE, self.bundle)
        self.manifest = self.bundle / "execution-plan.json"

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def run_script(self, script, *args):
        return subprocess.run([sys.executable, str(HERE / script), *map(str, args)], capture_output=True, text=True)

    def test_change_impact_analysis_traces_requirement_downstream(self):
        change = self.tmp / "change.json"
        change.write_text(json.dumps({"change_id":"CR-TEST-01","change_type":"REQUIREMENT","target_ids":["REQ-SALES-001"]}), encoding="utf-8")
        result = self.run_script("analyze_plan_change.py", self.manifest, change)
        self.assertEqual(result.returncode, 0, result.stderr + result.stdout)
        impact = json.loads(result.stdout)
        self.assertIn("WP-API-SALES-001", impact["directly_affected_work_packages"])
        self.assertIn("EC-API-SALES-001", impact["affected_execution_contracts"])
        self.assertIn("VC-API-SALES-001", impact["affected_verification_contracts"])
        self.assertFalse(impact["mutation_performed"])

    def test_work_package_revision_archives_and_refreshes_dependents(self):
        wp_path = self.bundle / "contracts/work-packages/WP-API-SALES-001.json"
        wp = json.loads(wp_path.read_text(encoding="utf-8"))
        wp["contract_revision"] = 2
        wp["contract_status"] = "DRAFT"
        replacement = self.tmp / "wp-r2.json"
        replacement.write_text(json.dumps(wp, ensure_ascii=False, indent=2), encoding="utf-8")
        result = self.run_script("archive_contract_revision.py", self.manifest, "--type", "WORK_PACKAGE", "--id", "WP-API-SALES-001", "--replacement", replacement, "--change-id", "CR-TEST-02")
        self.assertEqual(result.returncode, 0, result.stderr + result.stdout)
        summary = json.loads(result.stdout)
        self.assertEqual(len(summary["revisions"]), 3)
        plan = json.loads(self.manifest.read_text(encoding="utf-8"))
        self.assertEqual(plan["status"], "REPLANNING")
        self.assertEqual(plan["work_packages"][0]["contract_ref"]["revision"], 2)
        for collection in ("execution_contracts", "verification_contracts"):
            self.assertEqual(plan[collection][0]["contract_ref"]["revision"], 2)
        self.assertEqual(len(plan["contract_history"]), 3)
        self.assertTrue(self.manifest.with_suffix(".json.bak").exists())
        check = self.run_script("validate_contract_bundle.py", self.manifest)
        self.assertEqual(check.returncode, 0, check.stderr + check.stdout)

    def test_migration_creates_new_copy_and_blocks_unrefined_acceptance_criteria(self):
        self.assertTrue(OLD_FIXTURE.exists(), "v4.1.0 migration fixture must be available in the build workspace")
        source_manifest = OLD_FIXTURE / "execution-plan.json"
        source_bytes = source_manifest.read_bytes()
        output = self.tmp / "migrated"
        result = self.run_script("migrate_v410_bundle.py", source_manifest, output)
        self.assertEqual(result.returncode, 0, result.stderr + result.stdout)
        self.assertEqual(source_manifest.read_bytes(), source_bytes, "source v4.1.0 bundle must remain unchanged")
        plan = json.loads((output / "execution-plan.json").read_text(encoding="utf-8"))
        self.assertEqual(plan["schema_version"], "2.2.0")
        self.assertEqual(plan["status"], "REPLANNING")
        self.assertGreaterEqual(len(plan["contract_history"]), 1)
        validation = self.run_script("validate_contract_bundle.py", output / "execution-plan.json")
        self.assertNotEqual(validation.returncode, 0)
        self.assertIn("non-operational testability", validation.stdout)

    def test_evidence_integrity_apply_supersedes_changed_file_with_backup(self):
        plan = json.loads(self.manifest.read_text(encoding="utf-8"))
        artifact = self.bundle / "evidence" / "integrity.txt"
        artifact.parent.mkdir(parents=True, exist_ok=True)
        artifact.write_text("original evidence\n", encoding="utf-8")
        plan["evidence_registry"] = [{
            "evidence_id":"EV-INT-001", "evidence_type":"FILE", "locator":"evidence/integrity.txt",
            "sha256":hashlib.sha256(artifact.read_bytes()).hexdigest(), "created_at":"2026-12-28T10:00:00+03:00",
            "produced_by":"tester", "status":"CURRENT", "result":"PASS", "requirement_ids":[],
            "acceptance_criterion_ids":[], "work_package_ids":[], "planning_gate_ids":[], "limitations":[]
        }]
        self.manifest.write_text(json.dumps(plan, indent=2), encoding="utf-8")
        artifact.write_text("changed evidence\n", encoding="utf-8")
        check = self.run_script("check_evidence_integrity.py", self.manifest)
        self.assertEqual(check.returncode, 1, check.stdout + check.stderr)
        self.assertTrue(self.manifest.with_suffix(".json").exists())
        self.assertEqual(json.loads(self.manifest.read_text(encoding="utf-8"))["evidence_registry"][0]["status"], "CURRENT")
        applied = self.run_script("check_evidence_integrity.py", self.manifest, "--apply")
        self.assertEqual(applied.returncode, 1, applied.stdout + applied.stderr)
        self.assertTrue(self.manifest.with_suffix(".json.bak").exists())
        self.assertEqual(json.loads(self.manifest.read_text(encoding="utf-8"))["evidence_registry"][0]["status"], "SUPERSEDED")

    def test_empty_behavioral_campaign_cannot_be_claimed_passed(self):
        template = ROOT / "qualification" / "v4.6.0" / "behavioral-results-template.json"
        result = self.run_script("validate_qualification_evidence.py", template)
        self.assertEqual(result.returncode, 0, result.stderr + result.stdout)
        self.assertIn("NOT QUALIFIED", result.stdout)
        self.assertNotIn("all 44 scenario", result.stdout)

if __name__ == "__main__":
    unittest.main(verbosity=2)
