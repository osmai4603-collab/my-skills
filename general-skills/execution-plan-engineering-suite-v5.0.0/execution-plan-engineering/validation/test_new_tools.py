import json
import sys
import tempfile
import unittest
from pathlib import Path

VALIDATION_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(VALIDATION_DIR))

from assess_plan_quality import assess_plan_quality
from validate_contracts import validate_contract
from validate_markdown_sync import check_markdown_sync


class NewToolsTests(unittest.TestCase):
    def test_assess_plan_quality_computes_metrics_and_critical_path(self):
        plan = json.loads((VALIDATION_DIR / "fixtures/valid-minimal-plan.json").read_text(encoding="utf-8"))
        plan["work_packages"][0]["effort"]["duration_estimate"] = {"min": 1, "likely": 3, "max": 5, "unit": "HOURS"}
        report = assess_plan_quality(plan)
        self.assertEqual(report["metrics"]["requirement_coverage"]["ratio"], 1.0)
        self.assertTrue(report["metrics"]["critical_path"]["computable"])
        self.assertEqual(report["metrics"]["critical_path"]["critical_path_tasks"], ["P1-01"])
        self.assertEqual(report["metrics"]["critical_path"]["total_likely_duration"], 3.0)

    def test_validate_contracts_enforces_separation_and_adr_rules(self):
        wp = {
            "schema_version": "1.0.0", "work_package_id": "P1-01", "contract_revision": 1,
            "plan_id": "PLAN-DEMO", "plan_version": "1.0.0", "phase_id": "P1",
            "title": "Build auth", "work_purpose": "DELIVERY",
            "problem": "No auth", "objective": "Add auth",
            "scope": {"included": ["Login"], "excluded": ["SSO"]},
            "requirement_ids": ["REQ-001"],
            "acceptance_criteria": [{
                "criterion_id": "AC-001", "statement": "Login returns 200 with valid JWT.",
                "requirement_ids": ["REQ-001"], "verification_method": "API test",
                "expected_evidence": "JUnit report",
                "testability": {
                    "classification": "AUTOMATED_TEST",
                    "observable_condition": "HTTP 200 and JWT claim",
                    "pass_condition": "Status is 200 and sub is non-empty"
                }
            }]
        }
        self.assertEqual(validate_contract("work-package", wp), [])

        vrec = {
            "schema_version": "2.0.0", "record_id": "VREC-001", "plan_id": "PLAN-DEMO", "plan_version": "1.0.0",
            "work_package_id": "P1-01", "work_package_revision": 1,
            "execution_record_ref": "EREC-001", "verification_contract_ref": "VER-001",
            "verifier": "Agent-A", "executor": "Agent-A", "verified_at": "2026-12-31T00:00:00Z",
            "criterion_results": [{"criterion_id": "AC-001", "verdict": "PASS", "evidence_refs": ["E-001"], "evidence_sufficiency": {"required_testability": "AUTOMATED_TEST", "evidence_type": "AUTOMATED_TEST_REPORT", "observed_result": "All assertions passed", "failed_assertions": 0, "skipped_assertions": 0, "uncovered_gaps": []}}],
            "overall_verdict": "PASS",
            "notes": "Verification evidence only; acceptance is separate."
        }
        errs = validate_contract("verification-record", vrec)
        self.assertTrue(any("cannot be identical to executor" in e for e in errs))

    def test_validate_markdown_sync_detects_missing_and_synced_bundle(self):
        plan = json.loads((VALIDATION_DIR / "fixtures/valid-minimal-plan.json").read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory() as tmp:
            pdir = Path(tmp)
            (pdir / "execution-plan.json").write_text(json.dumps(plan), encoding="utf-8")
            self.assertTrue(check_markdown_sync(pdir))
            (pdir / "README.md").write_text("# PLAN-DEMO\nSee [P1](phases/P1-foundation.md)\n", encoding="utf-8")
            (pdir / "decisions.md").write_text("# Decisions\n", encoding="utf-8")
            (pdir / "change-log.md").write_text("# Change Log\n", encoding="utf-8")
            (pdir / "phases").mkdir()
            (pdir / "phases/P1-foundation.md").write_text("# P1\nTask P1-01\n", encoding="utf-8")
            self.assertEqual(check_markdown_sync(pdir), [])


if __name__ == "__main__":
    unittest.main()
