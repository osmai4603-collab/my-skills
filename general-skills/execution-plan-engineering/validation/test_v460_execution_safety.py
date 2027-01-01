#!/usr/bin/env python3
"""v4.6 path-policy, approval binding, output-scope and workspace-integrity regression tests."""
from __future__ import annotations
import base64, hashlib, json, os, subprocess, sys, tempfile, unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ES_VALIDATION = ROOT / "execution-safety" / "validation"
sys.path.insert(0, str(ES_VALIDATION))
from path_policy import matches, policy_check, validate_pattern, reject_symlink_components  # noqa: E402
from attestation_security import canonical_bytes  # noqa: E402
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey  # noqa: E402
from cryptography.hazmat.primitives.serialization import Encoding, PublicFormat  # noqa: E402

VALIDATOR = ES_VALIDATION / "validate_execution_record.py"


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run_git(root: Path, *args: str) -> str:
    return subprocess.run(["git", "-C", str(root), *args], check=True, text=True,
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE).stdout.strip()


def signed_envelope(payload: dict, key_id: str, private_key: Ed25519PrivateKey) -> dict:
    sig = private_key.sign(canonical_bytes(payload))
    return {"payload": payload, "signature": {
        "key_id": key_id, "algorithm": "Ed25519",
        "value": base64.b64encode(sig).decode("ascii")}}


class PathPolicyTests(unittest.TestCase):
    def test_single_star_does_not_cross_directory(self):
        self.assertTrue(matches("docs/contracts/sales/api.yaml", ["docs/contracts/sales/*.yaml"]))
        self.assertFalse(matches("docs/contracts/sales/nested/api.yaml", ["docs/contracts/sales/*.yaml"]))

    def test_globstar_crosses_directory_segments(self):
        self.assertTrue(matches("docs/contracts/sales/api.yaml", ["docs/contracts/sales/**/*.yaml"]))
        self.assertTrue(matches("docs/contracts/sales/nested/api.yaml", ["docs/contracts/sales/**/*.yaml"]))
        self.assertTrue(matches("main.py", ["**/*.py"]))
        self.assertTrue(matches("src/main.py", ["**/*.py"]))

    def test_invalid_globstar_form_is_rejected(self):
        with self.assertRaises(ValueError):
            validate_pattern("docs/**draft/*.md")

    def test_allow_deny_and_explicit_approval_modes_are_distinct(self):
        allow = {"mode": "ALLOW_LIST", "allow": ["docs/**"], "deny": ["secrets/**"], "permitted_operations": ["CREATE"]}
        deny = {"mode": "DENY_LIST", "allow": [], "deny": ["secrets/**"], "permitted_operations": ["CREATE"]}
        explicit = {"mode": "EXPLICIT_APPROVAL", "allow": [], "deny": ["secrets/**"], "permitted_operations": ["CREATE"]}
        self.assertEqual(policy_check("docs/a.md", "CREATE", allow, []), [])
        self.assertTrue(any("outside ALLOW_LIST" in e for e in policy_check("src/a.md", "CREATE", allow, [])))
        self.assertEqual(policy_check("src/a.md", "CREATE", deny, []), [])
        self.assertTrue(any("explicit signed scope grant" in e for e in policy_check("docs/a.md", "CREATE", explicit, [])))
        self.assertEqual(policy_check("docs/a.md", "CREATE", explicit, [], allow_scope_expansion=True), [])
        self.assertTrue(any("DENY_LIST" in e for e in policy_check("secrets/a.md", "CREATE", deny, [])))

    def test_permitted_operations_are_enforced(self):
        scope = {"mode": "DENY_LIST", "allow": [], "deny": [], "permitted_operations": ["CREATE"]}
        self.assertTrue(any("permitted_operations" in e for e in policy_check("docs/a.md", "DELETE", scope, [])))

    def test_protected_resources_cannot_be_overridden_by_scope_grant(self):
        scope = {"mode": "ALLOW_LIST", "allow": [], "deny": [], "permitted_operations": ["MODIFY"]}
        protected = [{"resource_id": "REQS", "path_patterns": ["governance/requirements/**"], "protected_operations": ["MODIFY"]}]
        errors = policy_check("governance/requirements/a.md", "MODIFY", scope, protected, allow_scope_expansion=True)
        self.assertTrue(any("protected resource REQS" in e for e in errors))

    def test_symlink_components_are_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp) / "repo"; root.mkdir()
            outside = Path(temp) / "outside"; outside.mkdir()
            (outside / "file.txt").write_text("x")
            (root / "link").symlink_to(outside, target_is_directory=True)
            with self.assertRaises(ValueError):
                reject_symlink_components(root, "link/file.txt")


class ExecutionRecordIntegrationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        base = Path(self.temp.name)
        self.repo = base / "repo"; self.repo.mkdir()
        self.evidence = base / "attestations"; self.evidence.mkdir()
        self.trust_path = base / "trust-store.json"
        self.now = datetime.now(timezone.utc).replace(microsecond=0)
        self.start = self.now - timedelta(minutes=10)
        self.approval_issued = self.now - timedelta(minutes=11)
        self.workspace_issued = self.now - timedelta(minutes=1)
        self.end = self.now + timedelta(seconds=5)

        run_git(self.repo, "init", "-q")
        run_git(self.repo, "config", "user.email", "epe-test@example.invalid")
        run_git(self.repo, "config", "user.name", "EPE test")
        (self.repo / "contracts").mkdir()
        (self.repo / "contracts" / "work-package.json").write_text('{"work_package_id":"WP-01"}\n')
        (self.repo / "contracts" / "execution-contract.json").write_text('{"execution_contract_id":"EC-01"}\n')
        run_git(self.repo, "add", "contracts")
        run_git(self.repo, "commit", "-qm", "baseline")
        self.commit = run_git(self.repo, "rev-parse", "HEAD")

        self.output_rel = "docs/contracts/sales/api.yaml"
        output_path = self.repo / self.output_rel
        output_path.parent.mkdir(parents=True)
        output_path.write_text("openapi: 3.1.0\n")

        self.approval_key = Ed25519PrivateKey.generate()
        self.workspace_key = Ed25519PrivateKey.generate()
        trust_keys = []
        for kid, key, trusted_for in [
            ("approval-key", self.approval_key, ["EXECUTION_APPROVAL"]),
            ("sandbox-key", self.workspace_key, ["EXECUTION_WORKSPACE"]),
        ]:
            pub = key.public_key().public_bytes(Encoding.Raw, PublicFormat.Raw)
            trust_keys.append({"key_id": kid, "algorithm": "Ed25519",
                               "public_key_base64": base64.b64encode(pub).decode("ascii"),
                               "valid_from": (self.now - timedelta(days=1)).isoformat(),
                               "valid_until": (self.now + timedelta(days=1)).isoformat(),
                               "trusted_for": trusted_for,
                               "approval_policy_refs": (["POL-PUBLISH"] if kid == "approval-key" else [])})
        self.trust_path.write_text(json.dumps({"schema_version": "1.0.0", "keys": trust_keys}, indent=2))

        self.wp_ref = {"contract_type": "WORK_PACKAGE", "id": "WP-01", "contract_revision": 1, "schema_version": "1.2.0"}
        self.ec_ref = {"contract_type": "EXECUTION", "id": "EC-01", "contract_revision": 1, "schema_version": "1.1.0"}
        self.intake = {
            "schema_version": "1.2.0", "intake_status": "READY_FOR_EXECUTION_SAFETY_PREFLIGHT",
            "tca_specification": "TCA-SPEC-001@1.0.0", "work_package_ref": {"id": "WP-01", "contract_revision": 1, "schema_version": "1.2.0"},
            "execution_contract_ref": {"id": "EC-01", "contract_revision": 1, "schema_version": "1.1.0"},
            "source_artifacts": {
                "work_package": {"path": "contracts/work-package.json", "sha256": sha(self.repo / "contracts/work-package.json")},
                "execution_contract": {"path": "contracts/execution-contract.json", "sha256": sha(self.repo / "contracts/execution-contract.json")}},
            "objective": "Create API contract", "expected_outcome": "API contract exists", "scope": {"included": ["API contract"]},
            "required_inputs": [], "expected_outputs": [{"output_id": "OUT-API", "required": True}],
            "execution_role": "IMPLEMENTER", "required_capabilities": ["FILE_WRITE"], "preconditions": [],
            "execution_steps": [{"step_id": "STEP-1", "description": "Create contract", "sequence": 1}],
            "allowed_actions": [
                {"action_id": "ACT-CREATE", "description": "Create API contract file", "approval_required": False},
                {"action_id": "ACT-PUBLISH", "description": "Publish approved contract", "approval_required": True}],
            "prohibited_actions": [{"action_id": "ACT-DELETE-PROD", "description": "Delete production data"}],
            "write_scope": {"mode": "ALLOW_LIST", "allow": ["docs/contracts/sales/**"], "deny": ["secrets/**"],
                            "permitted_operations": ["CREATE", "MODIFY"], "approval_required_for_scope_expansion": True,
                            "path_match_policy": "SEGMENT_AWARE_GLOB_V1", "symlink_policy": "DENY"},
            "protected_resources": [{"resource_id": "REQ-BASELINE", "description": "Approved requirements", "path_patterns": ["governance/requirements/**"], "protected_operations": ["MODIFY", "DELETE"]}],
            "change_constraints": [], "concurrency_policy": {}, "failure_policy": {}, "retry_policy": {},
            "rollback_policy": None, "checkpoint_policy": None, "handoff_requirements": [], "deviation_policy": {},
            "authority_expansion_permitted": False, "execution_authorized": False, "next_action": "Run safety preflight",
            "executor_constraints": {}, "dependency_readiness": {"required_refs_must_resolve": True, "approval_required_for_blocking_dependencies": True},
            "environment_requirements": [], "tool_requirements": [], "execution_strategy": {"mode": "SEQUENTIAL", "description": "single file change"},
            "resource_constraints": [], "approval_gates": [{"gate_id": "GATE-PUBLISH", "action_id": "ACT-PUBLISH", "approval_policy_ref": "POL-PUBLISH"}],
        }
        self.intake_path = base / "intake.json"; self.intake_path.write_text(json.dumps(self.intake, indent=2))
        self.record = {
            "record_type": "EXECUTION_RECORD", "schema_version": "1.2.0", "execution_record_id": "ER-001",
            "work_package_ref": self.wp_ref, "execution_contract_ref": self.ec_ref, "attempt_number": 1,
            "executor_ref": "planner-agent-session", "execution_status": "SUCCEEDED",
            "started_at": self.start.isoformat(), "ended_at": self.end.isoformat(),
            "actions_performed": [
                {"action_execution_id": "AX-001", "action_id": "ACT-CREATE", "details": "Created API contract", "approval_refs": []},
                {"action_execution_id": "AX-002", "action_id": "ACT-PUBLISH", "details": "Published API contract", "approval_refs": ["APR-001"]}],
            "change_set": [{"change_id": "CHG-001", "action_execution_id": "AX-001", "resource": self.output_rel,
                            "operation": "CREATE", "action_id": "ACT-CREATE", "approval_refs": []}],
            "outputs_produced": [{"output_id": "OUT-API", "artifact_ref": self.output_rel, "change_id": "CHG-001", "sha256": sha(output_path)}],
            "deviations": [], "approval_refs": ["APR-001"], "approval_evidence": [],
            "workspace_attestation": {}, "repository_commit": self.commit,
        }
        approval_payload = {
            "schema_version": "1.0.0", "attestation_type": "EXECUTION_APPROVAL",
            "issued_at": self.approval_issued.isoformat(), "expires_at": (self.now + timedelta(hours=1)).isoformat(),
            "subject": {"role": "EXECUTION_APPROVER", "identity": "release-approver", "principal_id": "principal-approval", "session_id": "session-approval"},
            "scope": {"approval_id": "APR-001", "decision": "APPROVE", "work_package_ref": self.wp_ref,
                      "execution_contract_ref": self.ec_ref, "action_ids": ["ACT-PUBLISH"],
                      "scope_grants": [], "approval_policy_ref": "POL-PUBLISH"}}
        approval_doc = signed_envelope(approval_payload, "approval-key", self.approval_key)
        approval_path = self.evidence / "approval.json"; approval_path.write_text(json.dumps(approval_doc, indent=2))
        self.record["approval_evidence"] = [{"approval_id": "APR-001", "path": "approval.json", "sha256": sha(approval_path)}]

        audit_doc = {
            "schema_version": "1.0.0", "audit_type": "FILESYSTEM_WRITE_AUDIT",
            "execution_record_id": "ER-001", "repository_commit": self.commit,
            "events": [{"event_id": "W-001", "path": self.output_rel, "operation": "CREATE", "action_id": "ACT-CREATE",
                        "timestamp": self.now.isoformat(), "process_id": "pid-test-01", "result": "APPLIED"}]
        }
        audit_path = self.evidence / "filesystem-write-audit.json"
        audit_path.write_text(json.dumps(audit_doc, indent=2))
        workspace_payload = {
            "schema_version": "1.0.0", "attestation_type": "EXECUTION_WORKSPACE",
            "issued_at": self.workspace_issued.isoformat(), "expires_at": (self.now + timedelta(hours=1)).isoformat(),
            "subject": {"role": "SANDBOX_ATTESTOR", "identity": "trusted-sandbox", "principal_id": "principal-sandbox", "session_id": "session-sandbox"},
            "scope": {"execution_record_id": "ER-001", "repository_commit": self.commit, "baseline_worktree_clean": True,
                      "changed_paths": [self.output_rel], "action_ids": ["ACT-CREATE", "ACT-PUBLISH"], "network_policy": "DENY",
                      "workspace_write_scope": "CONTRACT_SCOPE_ONLY", "process_tree_terminated": True,
                      "sandbox_policy_version": "sandbox-policy-1.0", "launcher_id": "trusted-launcher-01",
                      "filesystem_write_events_complete": True, "filesystem_write_events_source": "OS_AUDIT",
                      "filesystem_write_event_log_path": "filesystem-write-audit.json",
                      "filesystem_write_event_log_sha256": sha(audit_path)}}
        workspace_doc = signed_envelope(workspace_payload, "sandbox-key", self.workspace_key)
        workspace_path = self.evidence / "workspace.json"; workspace_path.write_text(json.dumps(workspace_doc, indent=2))
        self.record["workspace_attestation"] = {"path": "workspace.json", "sha256": sha(workspace_path),
                                                  "write_audit_path": "filesystem-write-audit.json", "write_audit_sha256": sha(audit_path)}
        self.record_path = base / "record.json"; self.record_path.write_text(json.dumps(self.record, indent=2))

    def tearDown(self):
        self.temp.cleanup()

    def invoke(self):
        return subprocess.run([sys.executable, str(VALIDATOR), str(self.intake_path), str(self.record_path),
                               "--bundle-root", str(self.repo), "--attestation-root", str(self.evidence),
                               "--trusted-keys", str(self.trust_path)], text=True, capture_output=True)

    def test_complete_signed_execution_record_passes(self):
        result = self.invoke()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_output_outside_allow_list_is_rejected(self):
        outside = self.repo / "src" / "private.yaml"; outside.parent.mkdir()
        outside.write_text("private: true\n")
        self.record["change_set"][0]["resource"] = "src/private.yaml"
        self.record["outputs_produced"][0]["artifact_ref"] = "src/private.yaml"
        self.record["outputs_produced"][0]["sha256"] = sha(outside)
        self.record_path.write_text(json.dumps(self.record, indent=2))
        result = self.invoke()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("outside ALLOW_LIST", result.stdout)

    def test_approval_must_authorize_exact_action_id(self):
        payload = {
            "schema_version": "1.0.0", "attestation_type": "EXECUTION_APPROVAL",
            "issued_at": self.approval_issued.isoformat(), "expires_at": (self.now + timedelta(hours=1)).isoformat(),
            "subject": {"role": "EXECUTION_APPROVER", "identity": "release-approver", "principal_id": "principal-approval", "session_id": "session-approval"},
            "scope": {"approval_id": "APR-001", "decision": "APPROVE", "work_package_ref": self.wp_ref,
                      "execution_contract_ref": self.ec_ref, "action_ids": ["ACT-CREATE"],
                      "scope_grants": [], "approval_policy_ref": "POL-PUBLISH"}}
        p = self.evidence / "approval.json"; p.write_text(json.dumps(signed_envelope(payload, "approval-key", self.approval_key), indent=2))
        self.record["approval_evidence"][0]["sha256"] = sha(p)
        self.record_path.write_text(json.dumps(self.record, indent=2))
        result = self.invoke()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("does not authorize action_id ACT-PUBLISH", result.stdout)

    def test_unrecorded_workspace_change_is_rejected(self):
        rogue = self.repo / "README.untracked"; rogue.write_text("not in change_set\n")
        result = self.invoke()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("actual Git changed paths differ", result.stdout)

    def test_change_must_reference_exact_action_execution(self):
        self.record["change_set"][0]["action_execution_id"] = "AX-UNKNOWN"
        self.record_path.write_text(json.dumps(self.record, indent=2))
        result = self.invoke()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("not linked to a performed action_execution_id", result.stdout)

    def test_filesystem_write_audit_must_match_change_set(self):
        audit_path = self.evidence / "filesystem-write-audit.json"
        audit = json.loads(audit_path.read_text())
        audit["events"][0]["path"] = "docs/other.yaml"
        audit_path.write_text(json.dumps(audit, indent=2))
        # Update both externally referenced hashes to isolate event-to-change consistency.
        self.record["workspace_attestation"]["write_audit_sha256"] = sha(audit_path)
        ws_path = self.evidence / "workspace.json"
        env = json.loads(ws_path.read_text())
        env["payload"]["scope"]["filesystem_write_event_log_sha256"] = sha(audit_path)
        ws_path.write_text(json.dumps(signed_envelope(env["payload"], "sandbox-key", self.workspace_key), indent=2))
        self.record["workspace_attestation"]["sha256"] = sha(ws_path)
        self.record_path.write_text(json.dumps(self.record, indent=2))
        result = self.invoke()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("filesystem write audit events differ", result.stdout)

    def test_filesystem_write_audit_hash_is_verified(self):
        audit_path = self.evidence / "filesystem-write-audit.json"
        audit_path.write_text(audit_path.read_text() + " ")
        result = self.invoke()
        self.assertNotEqual(result.returncode, 0)
        self.assertTrue("filesystem write audit log SHA-256 mismatch" in result.stdout or "workspace attestation SHA-256 mismatch" in result.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)
