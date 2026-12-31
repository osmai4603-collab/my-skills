"""Governance and external qualification interface tests for v4.2.0."""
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

def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))

def dump(path, value):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

class V420GovernanceTests(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="epe-v420-gov-"))
        self.bundle = self.tmp / "bundle"
        shutil.copytree(FIXTURE, self.bundle)
        self.manifest = self.bundle / "execution-plan.json"

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def run_tool(self, name, *args):
        return subprocess.run([sys.executable, str(HERE / name), *map(str, args)], capture_output=True, text=True, timeout=20)

    def test_architecture_decision_template_is_valid_as_proposed(self):
        example = ROOT / "execution-plan-engineering" / "contracts" / "examples" / "architecture-decision-record.example.json"
        result = self.run_tool("validate_architecture_decision.py", example)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("status=PROPOSED", result.stdout)

    def test_approved_architecture_decision_rejects_unresolved_placeholder_evidence(self):
        adr = load(ROOT / "execution-plan-engineering" / "contracts" / "examples" / "architecture-decision-record.example.json")
        adr["status"] = "APPROVED"
        adr["selected_alternative_id"] = "ALT-001"
        adr["approved_by"] = "release-authority"
        adr["approved_at"] = "2026-12-28T10:00:00+03:00"
        adr["approval_ref"] = "APR-001"
        path = self.tmp / "adr.json"
        dump(path, adr)
        result = self.run_tool("validate_architecture_decision.py", path)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("placeholder evidence", result.stdout)
        self.assertIn("requires --plan-manifest", result.stdout)

    def test_weighted_adr_rejects_lower_scoring_selected_option_without_override(self):
        adr = load(ROOT / "execution-plan-engineering" / "contracts" / "examples" / "architecture-decision-record.example.json")
        adr["evaluation"]["method"] = "WEIGHTED_DECISION_MATRIX"
        adr["evaluation"]["criteria"][0]["scores"] = {"ALT-001": 1, "ALT-002": 5}
        adr["selected_alternative_id"] = "ALT-001"
        path = self.tmp / "adr.json"
        dump(path, adr)
        result = self.run_tool("validate_architecture_decision.py", path)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("not the highest weighted score", result.stdout)

    def test_editor_host_template_is_incomplete_not_qualified(self):
        template = ROOT / "qualification" / "v4.6.0" / "editor-host-results-template.json"
        result = self.run_tool("validate_editor_host_qualification.py", template)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("NOT QUALIFIED", result.stdout)
        self.assertNotIn("HOST CAMPAIGNS PASSED", result.stdout)

    def test_execution_record_must_match_intake_and_hash_successful_outputs(self):
        intake_path = self.tmp / "intake.json"
        make_intake = self.run_tool("validate_execution_intake.py", self.manifest, "--work-package", "WP-API-SALES-001", "--execution-contract", "EC-API-SALES-001", "--output", intake_path)
        self.assertEqual(make_intake.returncode, 0, make_intake.stdout + make_intake.stderr)
        intake = load(intake_path)
        output_path = self.bundle / "docs" / "contracts" / "sales" / "sales-api-contract.yaml"
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text("openapi: 3.1.0\ninfo:\n  title: Test Sales API\n  version: 1.0.0\n", encoding="utf-8")
        record = {
            "record_type":"EXECUTION_RECORD", "schema_version":"1.1.0", "execution_record_id":"ER-QUAL-001",
            "work_package_ref":{"contract_type":"WORK_PACKAGE", "id":intake["work_package_ref"]["id"], "contract_revision":intake["work_package_ref"]["contract_revision"], "schema_version":intake["work_package_ref"]["schema_version"]},
            "execution_contract_ref":{"contract_type":"EXECUTION", "id":intake["execution_contract_ref"]["id"], "contract_revision":intake["execution_contract_ref"]["contract_revision"], "schema_version":intake["execution_contract_ref"]["schema_version"]},
            "attempt_number":1, "executor_ref":"test-executor-agent", "execution_status":"SUCCEEDED",
            "started_at":"2026-12-28T10:00:00+03:00", "ended_at":"2026-12-28T10:05:00+03:00",
            "actions_performed":["Create contract artifacts in the approved output area"], "change_set":[{"resource":"docs/contracts/sales/sales-api-contract.yaml","operation":"CREATE"}],
            "outputs_produced":[{"output_id":"SALES-API-CONTRACT", "artifact_ref":"docs/contracts/sales/sales-api-contract.yaml", "sha256":hashlib.sha256(output_path.read_bytes()).hexdigest()}],
            "deviations":[]
        }
        record_path = self.tmp / "execution-record.json"
        dump(record_path, record)
        validator = ROOT / "execution-safety" / "validation" / "validate_execution_record.py"
        result = subprocess.run([sys.executable, str(validator), str(intake_path), str(record_path), "--bundle-root", str(self.bundle)], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        record["outputs_produced"][0]["sha256"] = "0" * 64
        dump(record_path, record)
        bad = subprocess.run([sys.executable, str(validator), str(intake_path), str(record_path), "--bundle-root", str(self.bundle)], capture_output=True, text=True)
        self.assertNotEqual(bad.returncode, 0)
        self.assertIn("SHA-256 mismatch", bad.stdout)

    def build_audit_report(self, report_path):
        plan = load(self.manifest)
        evidence_file = self.bundle / "evidence" / "audit-review.md"
        evidence_file.parent.mkdir(parents=True, exist_ok=True)
        evidence_file.write_text("Independent audit evidence for test fixture.\n", encoding="utf-8")
        digest = hashlib.sha256(evidence_file.read_bytes()).hexdigest()
        plan.setdefault("evidence_registry", []).append({
            "evidence_id": "EV-AUDIT-001", "evidence_type": "FILE", "locator": "evidence/audit-review.md",
            "sha256": digest, "created_at": "2026-12-28T10:00:00+03:00", "produced_by": "independent-auditor",
            "status": "CURRENT", "result": "PASS", "requirement_ids": [], "acceptance_criterion_ids": [],
            "work_package_ids": [], "planning_gate_ids": [], "limitations": ["Synthetic test evidence only."]
        })
        dump(self.manifest, plan)
        coverage = []
        for group, kind, id_field in (
            ("work_packages", "WORK_PACKAGE", "work_package_id"),
            ("execution_contracts", "EXECUTION", "execution_contract_id"),
            ("verification_contracts", "VERIFICATION", "verification_contract_id"),
        ):
            for item in plan.get(group, []):
                ref = item["contract_ref"]
                coverage.append({"contract_type": kind, "id": item[id_field], "contract_revision": ref["revision"],
                                 "schema_version": ref["schema_version"], "review_status": "PASS"})
        checks = [{"check_id": f"TCA-AUD-{i:03d}", "status": "PASS", "evidence_refs": ["EV-AUDIT-001"],
                   "notes": "Checked against frozen contract and evidence references."} for i in range(1, 13)]
        report = {
            "record_type": "TCA_PLAN_AUDIT_REPORT", "schema_version": "1.0.0", "audit_id": "AUD-TEST-001",
            "audit_status": "COMPLETED", "decision": "ACCEPTED",
            "plan_snapshot": {"plan_id": plan["plan_id"], "plan_version": plan["plan_version"],
                              "manifest_path": "execution-plan.json", "manifest_sha256": hashlib.sha256(self.manifest.read_bytes()).hexdigest()},
            "auditor": {"skill_name": "execution-plan-auditor", "skill_version": "1.0.0", "agent_identity": "auditor-agent",
                        "reviewer": "independent-reviewer", "reviewed_at": "2026-12-28T10:00:00+03:00"},
            "contract_coverage": coverage, "checks": checks, "findings": [],
            "summary": {"critical": 0, "high": 0, "medium": 0, "low": 0, "info": 0},
            "limitations": ["Synthetic integration-test report; not an actual project audit."]
        }
        dump(report_path, report)
        return report

    def test_tca_audit_report_accepts_complete_frozen_evidence_and_rejects_unknown_evidence(self):
        report_path = self.tmp / "audit-report.json"
        report = self.build_audit_report(report_path)
        result = self.run_tool("validate_tca_audit_report.py", self.manifest, report_path)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("covers all", result.stdout)
        report["checks"][0]["evidence_refs"] = ["EV-NOT-REGISTERED"]
        dump(report_path, report)
        bad = self.run_tool("validate_tca_audit_report.py", self.manifest, report_path)
        self.assertNotEqual(bad.returncode, 0)
        self.assertIn("unregistered evidence", bad.stdout)

if __name__ == "__main__":
    unittest.main(verbosity=2)
