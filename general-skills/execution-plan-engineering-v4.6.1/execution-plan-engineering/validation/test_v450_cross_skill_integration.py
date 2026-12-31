#!/usr/bin/env python3
"""Cross-skill contract tests for EPE 4.5.0 and Execution Safety 3.4.0.

These are local contract/integration tests, not live agent qualification.
"""
from __future__ import annotations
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
EPE_INTAKE = HERE / "validate_execution_intake.py"
ES_INTAKE = ROOT / "execution-safety" / "validation" / "validate_tca_intake.py"
ES_RECORD = ROOT / "execution-safety" / "validation" / "validate_execution_record.py"
EPE_BUNDLE = HERE / "validate_contract_bundle.py"
EPE_VERIFY = HERE / "validate_verification_record.py"


def run(args: list[str | Path], *, cwd: Path | None = None) -> subprocess.CompletedProcess[str]:
    return subprocess.run([sys.executable, *map(str, args)], cwd=cwd,
                          text=True, capture_output=True, timeout=120)


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


class V450CrossSkillIntegrationTests(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="epe-v450-es340-"))
        self.repo = self.tmp / "repository"
        shutil.copytree(FIXTURE, self.repo)
        (self.repo / "docs/contracts/sales").mkdir(parents=True, exist_ok=True)
        (self.repo / "records").mkdir(parents=True, exist_ok=True)
        (self.repo / "evidence").mkdir(parents=True, exist_ok=True)
        (self.repo / "verification").mkdir(parents=True, exist_ok=True)
        self.output = self.repo / "docs/contracts/sales/sales-api-contract.yaml"
        self.output.write_text(
            "openapi: 3.1.0\ninfo:\n  title: Sales API\n  version: 1.0.0\n",
            encoding="utf-8")
        self.intake_path = self.tmp / "tca-intake.json"
        self.record_path = self.tmp / "execution-record.json"
        self.verification_path = self.repo / "records/verification-record.json"
        self.index_path = self.repo / "verification/evidence-index.json"
        self.verifier = "independent-reviewer-01"
        self._generate_intake()

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def _manifest(self) -> Path:
        return self.repo / "execution-plan.json"

    def _generate_intake(self) -> subprocess.CompletedProcess[str]:
        return run([EPE_INTAKE, self._manifest(), "--work-package", "WP-API-SALES-001",
                    "--execution-contract", "EC-API-SALES-001", "--output", self.intake_path])

    def _load_intake(self) -> dict:
        return json.loads(self.intake_path.read_text(encoding="utf-8"))

    def _validate_intake(self, intake_path: Path | None = None) -> subprocess.CompletedProcess[str]:
        return run([ES_INTAKE, intake_path or self.intake_path, "--bundle-root", self.repo])

    def _write_execution_record(self, *, actions=None, changes=None, outputs=None) -> dict:
        record = {
            "record_type": "EXECUTION_RECORD",
            "schema_version": "1.1.0",
            "execution_record_id": "ER-SALES-001",
            "work_package_ref": {
                "contract_type": "WORK_PACKAGE", "id": "WP-API-SALES-001",
                "contract_revision": 1, "schema_version": "1.2.0"},
            "execution_contract_ref": {
                "contract_type": "EXECUTION", "id": "EC-API-SALES-001",
                "contract_revision": 1, "schema_version": "1.0.0"},
            "attempt_number": 1,
            "executor_ref": "execution-agent-fixture",
            "execution_status": "SUCCEEDED",
            "started_at": "2026-12-31T01:00:00+03:00",
            "ended_at": "2026-12-31T01:05:00+03:00",
            "actions_performed": actions if actions is not None else [
                "Create contract artifacts in the approved output area", "Run schema validation"],
            "approval_refs": [],
            "change_set": changes if changes is not None else [{
                "resource": "docs/contracts/sales/sales-api-contract.yaml", "operation": "CREATE"}],
            "outputs_produced": outputs if outputs is not None else [{
                "output_id": "SALES-API-CONTRACT",
                "artifact_ref": "docs/contracts/sales/sales-api-contract.yaml",
                "revision": "1", "sha256": digest(self.output)}],
            "deviations": [],
            "failure_details": {"summary": "No failure", "side_effect_state": "NONE",
                                "recovery_required": False},
            "recovery_state": {"state": "NOT_REQUIRED"}
        }
        self.record_path.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        return record

    def _write_verification(self):
        criteria = [
            ("AC-001", "EV-REQUEST-RESPONSE-SCHEMAS", "Request and response schemas were inspected."),
            ("AC-002", "EV-ERROR-MODEL-REVIEW", "The common error model was reviewed."),
            ("AC-003", "EV-VERSIONING-REVIEW", "Versioning compatibility rules were analyzed."),
        ]
        index_rows = []
        results = []
        for cid, eid, rationale in criteria:
            rel = f"evidence/{eid}.md"
            p = self.repo / rel
            p.write_text(f"Independent evidence for {cid}: {rationale}\n", encoding="utf-8")
            index_rows.append({"evidence_id": eid, "path": rel, "sha256": digest(p), "criterion_ids": [cid]})
            results.append({"criterion_id": cid, "result": "PASSED", "evidence_refs": [eid], "rationale": rationale})
        vr = {
            "record_type": "VERIFICATION_RECORD", "schema_version": "1.1.0",
            "verification_record_id": "VR-SALES-001",
            "work_package_ref": {"contract_type": "WORK_PACKAGE", "id": "WP-API-SALES-001",
                                   "contract_revision": 1, "schema_version": "1.2.0"},
            "verification_contract_ref": {"contract_type": "VERIFICATION", "id": "VC-API-SALES-001",
                                           "contract_revision": 1, "schema_version": "1.0.0"},
            "execution_record_refs": [{"record_type": "EXECUTION_RECORD", "id": "ER-SALES-001", "schema_version": "1.1.0"}],
            "verifier_ref": self.verifier, "verification_status": "PASSED",
            "criterion_results": results,
            "evidence_refs": [x[1] for x in criteria], "defects": [], "deviations": [],
            "started_at": "2026-12-31T01:06:00+03:00", "ended_at": "2026-12-31T01:09:00+03:00"
        }
        self.verification_path.write_text(json.dumps(vr, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        self.index_path.write_text(json.dumps({"verification_record_id": "VR-SALES-001", "evidence": index_rows},
                                              ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        return vr

    def _validate_record(self) -> subprocess.CompletedProcess[str]:
        return run([ES_RECORD, self.intake_path, self.record_path, "--bundle-root", self.repo])

    def _validate_verification(self) -> subprocess.CompletedProcess[str]:
        return run([EPE_VERIFY, "--verification-record", self.verification_path,
                    "--execution-record", self.record_path, "--bundle-root", self.repo,
                    "--manifest", self._manifest(), "--evidence-root", self.repo,
                    "--evidence-index", "verification/evidence-index.json",
                    "--expected-verifier", self.verifier])

    def test_01_native_intake_v11_is_generated_and_validated_by_execution_safety(self):
        d = self._load_intake()
        self.assertEqual(d["schema_version"], "1.1.0")
        result = self._validate_intake()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("preserves the authority boundary", result.stdout)
        self.assertFalse(d["execution_authorized"])
        self.assertFalse(d["authority_expansion_permitted"])

    def test_02_complete_execution_contract_control_surface_is_projected(self):
        ec = json.loads((self.repo / "contracts/execution/EC-API-SALES-001.json").read_text())
        ec["executor_constraints"] = {"agent_class": "restricted"}
        ec["environment_requirements"] = ["isolated workspace"]
        ec["tool_requirements"] = ["jsonschema"]
        ec["resource_constraints"] = ["one writer"]
        ec["approval_gates"] = [{"gate_id": "APP-01", "action": "Publish contract", "approval_ref": "APR-01"}]
        ec["dependency_readiness"] = {"required_refs_must_resolve": True,
                                       "approval_required_for_blocking_dependencies": True}
        ec["execution_strategy"] = {"mode": "SEQUENTIAL", "description": "Do each step in order."}
        (self.repo / "contracts/execution/EC-API-SALES-001.json").write_text(json.dumps(ec, indent=2) + "\n")
        # Re-pin the manifest source digest by regenerating from the same exact contract bytes.
        generated = self._generate_intake()
        self.assertEqual(generated.returncode, 0, generated.stdout + generated.stderr)
        result = self._load_intake()
        for field in ("executor_constraints", "environment_requirements", "tool_requirements",
                      "resource_constraints", "approval_gates", "dependency_readiness", "execution_strategy"):
            self.assertEqual(result[field], ec[field])
        valid = self._validate_intake()
        self.assertEqual(valid.returncode, 0, valid.stdout + valid.stderr)

    def test_03_epe_generator_rejects_path_traversal_before_reading_external_contract(self):
        external = self.repo.parent / "outside-work-package.json"
        shutil.copy2(self.repo / "contracts/work-packages/WP-API-SALES-001.json", external)
        manifest = self._manifest()
        data = json.loads(manifest.read_text())
        data["work_packages"][0]["contract_ref"]["path"] = "../outside-work-package.json"
        manifest.write_text(json.dumps(data, indent=2) + "\n")
        result = self._generate_intake()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("unsafe or inconsistent source contract reference", result.stdout + result.stderr)

    def test_04_epe_generator_rejects_manifest_contract_revision_mismatch(self):
        manifest = self._manifest()
        data = json.loads(manifest.read_text())
        data["work_packages"][0]["contract_ref"]["revision"] = 99
        manifest.write_text(json.dumps(data, indent=2) + "\n")
        result = self._generate_intake()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("does not match the exact contract identity/revision/schema", result.stdout + result.stderr)

    def test_05_execution_safety_rejects_authority_grant_in_modified_intake(self):
        d = self._load_intake(); d["execution_authorized"] = True
        bad = self.tmp / "authority-granted-intake.json"
        bad.write_text(json.dumps(d, indent=2) + "\n")
        result = self._validate_intake(bad)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("execution_authorized'] False was expected", result.stdout + result.stderr)

    def test_06_execution_safety_rejects_intake_projection_tampering(self):
        d = self._load_intake(); d["approval_gates"] = [{"gate_id": "FAKE", "action": "Deploy"}]
        bad = self.tmp / "tampered-intake.json"
        bad.write_text(json.dumps(d, indent=2) + "\n")
        result = self._validate_intake(bad)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("intake field approval_gates differs", result.stdout + result.stderr)

    def test_07_execution_safety_rejects_source_contract_mutation_after_intake(self):
        source = self.repo / "contracts/execution/EC-API-SALES-001.json"
        d = json.loads(source.read_text()); d["allowed_actions"].append("Deploy to production")
        source.write_text(json.dumps(d, indent=2) + "\n")
        result = self._validate_intake()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("source hash mismatch", result.stdout + result.stderr)

    def test_08_valid_execution_record_matches_permissions_scope_and_outputs(self):
        self._write_execution_record()
        result = self._validate_record()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("matches its TCA Intake", result.stdout)

    def test_09_execution_record_rejects_unlisted_or_prohibited_action(self):
        self._write_execution_record(actions=["Modify backend source code"])
        result = self._validate_record()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("prohibited action", result.stdout + result.stderr)

    def test_10_execution_record_rejects_change_outside_allow_list(self):
        self._write_execution_record(changes=[{"resource": "src/main.go", "operation": "MODIFY"}])
        result = self._validate_record()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("outside ALLOW_LIST", result.stdout + result.stderr)

    def test_11_execution_record_rejects_disallowed_operation(self):
        self._write_execution_record(changes=[{"resource": "docs/contracts/sales/sales-api-contract.yaml",
                                               "operation": "DELETE"}])
        result = self._validate_record()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("operation is not permitted", result.stdout + result.stderr)

    def test_12_execution_record_requires_all_mandatory_outputs(self):
        self._write_execution_record(outputs=[])
        result = self._validate_record()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("missing required outputs", result.stdout + result.stderr)

    def test_13_execution_record_rejects_output_digest_tampering(self):
        record = self._write_execution_record()
        record["outputs_produced"][0]["sha256"] = "0" * 64
        self.record_path.write_text(json.dumps(record, indent=2) + "\n")
        result = self._validate_record()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("SHA-256 mismatch", result.stdout + result.stderr)

    def test_14_verification_record_exact_criteria_and_evidence_index_pass(self):
        self._write_execution_record()
        record_result = self._validate_record()
        self.assertEqual(record_result.returncode, 0, record_result.stdout + record_result.stderr)
        self._write_verification()
        result = self._validate_verification()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("covers its criteria", result.stdout)

    def test_15_verification_record_rejects_tampered_evidence(self):
        self._write_execution_record(); self._write_verification()
        evidence = self.repo / "evidence/EV-ERROR-MODEL-REVIEW.md"
        evidence.write_text("tampered after verification\n")
        result = self._validate_verification()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("verification evidence hash mismatch", result.stdout + result.stderr)

    def test_16_verification_record_rejects_wrong_reviewer_identity(self):
        self._write_execution_record(); self._write_verification()
        result = run([EPE_VERIFY, "--verification-record", self.verification_path,
                      "--execution-record", self.record_path, "--bundle-root", self.repo,
                      "--manifest", self._manifest(), "--evidence-root", self.repo,
                      "--evidence-index", "verification/evidence-index.json",
                      "--expected-verifier", "executor-agent"])
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("does not match the independently attested reviewer", result.stdout + result.stderr)

    def test_17_plan_bundle_manifest_stays_valid_for_the_handoff_source(self):
        result = run([EPE_BUNDLE, self._manifest()])
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_18_approval_gate_action_requires_matching_approval_reference(self):
        ec_path = self.repo / "contracts/execution/EC-API-SALES-001.json"
        ec = json.loads(ec_path.read_text(encoding="utf-8"))
        ec["allowed_actions"].append("Publish approved contract")
        ec["approval_gates"] = [{"gate_id": "GATE-PUBLISH", "action": "Publish approved contract", "approval_ref": "APR-PUBLISH-001"}]
        ec_path.write_text(json.dumps(ec, indent=2) + "\n", encoding="utf-8")
        generated = self._generate_intake()
        self.assertEqual(generated.returncode, 0, generated.stdout + generated.stderr)
        self._write_execution_record(actions=["Publish approved contract"])
        rejected = self._validate_record()
        self.assertNotEqual(rejected.returncode, 0)
        self.assertIn("missing approval reference", rejected.stdout + rejected.stderr)
        record = json.loads(self.record_path.read_text(encoding="utf-8"))
        record["approval_refs"] = ["APR-PUBLISH-001"]
        self.record_path.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
        accepted = self._validate_record()
        self.assertEqual(accepted.returncode, 0, accepted.stdout + accepted.stderr)

    def test_19_approval_gate_without_reference_in_contract_blocks_action(self):
        ec_path = self.repo / "contracts/execution/EC-API-SALES-001.json"
        ec = json.loads(ec_path.read_text(encoding="utf-8"))
        ec["allowed_actions"].append("Publish approved contract")
        ec["approval_gates"] = [{"gate_id": "GATE-PUBLISH", "action": "Publish approved contract"}]
        ec_path.write_text(json.dumps(ec, indent=2) + "\n", encoding="utf-8")
        generated = self._generate_intake()
        self.assertEqual(generated.returncode, 0, generated.stdout + generated.stderr)
        self._write_execution_record(actions=["Publish approved contract"])
        rejected = self._validate_record()
        self.assertNotEqual(rejected.returncode, 0)
        self.assertIn("has no approval_ref", rejected.stdout + rejected.stderr)

    def test_20_duplicate_approval_references_are_rejected(self):
        self._write_execution_record()
        record = json.loads(self.record_path.read_text(encoding="utf-8"))
        record["approval_refs"] = ["APR-1", "APR-1"]
        self.record_path.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
        rejected = self._validate_record()
        self.assertNotEqual(rejected.returncode, 0)
        self.assertIn("duplicate approval_refs", rejected.stdout + rejected.stderr)


if __name__ == "__main__":
    unittest.main(verbosity=2)
