from __future__ import annotations
import json, tempfile, hashlib, unittest, base64, subprocess
from datetime import datetime, timedelta, timezone
from pathlib import Path
import sys
from jsonschema import Draft202012Validator, FormatChecker
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from cryptography.hazmat.primitives.serialization import Encoding, PublicFormat
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT/"execution-safety/validation"))
from validate_security_assurance import SCHEMA as SECURITY_SCHEMA, validate as validate_security
from attestation_security import canonical_bytes

def load(path): return json.loads(path.read_text(encoding="utf-8"))

class V490UnifiedBundleTests(unittest.TestCase):
    def test_security_assurance_schema_is_valid(self):
        Draft202012Validator.check_schema(load(SECURITY_SCHEMA))
    def test_security_assurance_example_matches_schema(self):
        schema=load(SECURITY_SCHEMA); example=load(ROOT/"execution-safety/templates/security-assurance-record.example.json")
        self.assertEqual(list(Draft202012Validator(schema,format_checker=FormatChecker()).iter_errors(example)),[])
    def test_completion_decision_schema_and_example_are_valid(self):
        schema=load(ROOT/"execution-plan-engineering/templates/contracts/completion-decision.schema.json")
        example=load(ROOT/"execution-plan-engineering/templates/contracts/completion-decision.example.json")
        Draft202012Validator.check_schema(schema)
        self.assertEqual(list(Draft202012Validator(schema,format_checker=FormatChecker()).iter_errors(example)),[])
    @unittest.skipUnless(
        (ROOT / "shared" / "CONTRACT-REGISTRY-v5.0.0.json").is_file(),
        "Suite-level registry path check requires the parent suite layout.",
    )
    def test_contract_registry_points_to_existing_current_contracts(self):
        registry=load(ROOT/"shared/CONTRACT-REGISTRY-v5.0.0.json")
        for entry in registry["current_contracts"]:
            self.assertTrue((ROOT/entry["path"]).is_file(),entry["name"])
    @unittest.skipUnless(
        (ROOT / "PACKAGE-MANIFEST.json").is_file(),
        "Suite-level package manifest check requires the parent suite layout.",
    )
    def test_package_manifest_matches_suite_and_validation_inventory(self):
        manifest=load(ROOT/"PACKAGE-MANIFEST.json")
        registry=load(ROOT/"shared/CONTRACT-REGISTRY-v5.0.0.json")
        self.assertEqual(manifest["suite_version"],"5.0.0")
        self.assertEqual(manifest["contract_registry"],"shared/CONTRACT-REGISTRY-v5.0.0.json")
        self.assertEqual(registry["suite_version"],manifest["suite_version"])
        self.assertEqual(manifest["local_validation"]["automated_tests"]["failed"],0)

    @unittest.skipUnless(
        (ROOT / "shared" / "CONTRACT-REGISTRY-v5.0.0.json").is_file(),
        "Suite-level cross-skill version check requires the parent suite layout.",
    )
    def test_skills_and_registry_are_version_aligned(self):
        for file in [ROOT/"execution-plan-engineering/SKILL.md",ROOT/"execution-safety/SKILL.md"]:
            self.assertIn('version: "5.0.0"',file.read_text(encoding="utf-8"))
        self.assertEqual(load(ROOT/"shared/CONTRACT-REGISTRY-v5.0.0.json")["suite_version"],"5.0.0")
    def test_security_policy_uses_fail_closed_path_match_and_symlink_denial(self):
        schema=load(SECURITY_SCHEMA); props=schema["properties"]["write_scope"]["properties"]
        self.assertEqual(props["path_match_policy"]["const"],"SEGMENT_AWARE_GLOB_V1")
        self.assertEqual(props["symlink_policy"]["const"],"DENY")
    def test_security_record_cannot_expand_authority(self):
        schema=load(SECURITY_SCHEMA)
        self.assertIs(schema["properties"]["authority_expansion_permitted"]["const"],False)
    def _make_controlled_case(self, root):
        evidence=root/"evidence"; evidence.mkdir()
        workspace=root/"workspace"; workspace.mkdir()
        (workspace/"src").mkdir(); target=workspace/"src"/"sample.py"; target.write_text("value = 1\n")
        execution={"record_id":"EREC-01","plan_id":"PLAN-01","plan_version":"1.0.0","work_package_id":"WP-01"}
        record_path=evidence/"execution-record.json"; record_path.write_text(json.dumps(execution))
        digest=lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
        doc={
            "schema_version":"1.0.0","record_id":"SAR-01","plan_ref":{"plan_id":"PLAN-01","plan_version":"1.0.0"},
            "work_package_ref":{"id":"WP-01","revision":1,"schema_version":"1.0.0"},
            "execution_contract_ref":{"id":"EC-01","revision":1,"schema_version":"1.0.0"},
            "execution_record_ref":{"record_id":"EREC-01","path":"execution-record.json","sha256":digest(record_path)},
            "assurance_level":"CONTROLLED","executor":{"identity":"executor"},"repository_commit":"a"*40,
            "write_scope":{"mode":"ALLOW_LIST","allow":["src/**"],"deny":["secrets/**"],"permitted_operations":["CREATE","MODIFY"],"approval_required_for_scope_expansion":True,"path_match_policy":"SEGMENT_AWARE_GLOB_V1","symlink_policy":"DENY"},
            "protected_resources":[],"allowed_actions":[{"action_id":"ACT-EDIT","approval_required":False}],"prohibited_actions":[],"approval_gates":[],
            "action_events":[{"action_execution_id":"AX-01","action_id":"ACT-EDIT","occurred_at":"2026-12-31T08:00:00Z","approval_refs":[]}],
            "changes":[{"change_id":"CHG-01","action_execution_id":"AX-01","action_id":"ACT-EDIT","resource":"src/sample.py","operation":"MODIFY","approval_refs":[]}],
            "outputs":[{"output_id":"OUT-01","change_id":"CHG-01","artifact_ref":"src/sample.py","sha256":digest(target)}],
            "approval_attestations":[],"authority_expansion_permitted":False
        }
        return doc,evidence,workspace
    def test_controlled_security_record_validates_against_exact_execution_record_and_output(self):
        with tempfile.TemporaryDirectory() as temp:
            doc,evidence,workspace=self._make_controlled_case(Path(temp))
            self.assertEqual(validate_security(doc,evidence,workspace,None,None),[])
    def test_controlled_security_record_rejects_path_outside_allow_list(self):
        with tempfile.TemporaryDirectory() as temp:
            doc,evidence,workspace=self._make_controlled_case(Path(temp))
            doc["changes"][0]["resource"]="secrets/hidden.txt"
            errors=validate_security(doc,evidence,workspace,None,None)
            self.assertTrue(any("DENY_LIST" in x or "outside ALLOW_LIST" in x for x in errors),errors)
    def test_controlled_security_record_rejects_output_hash_mismatch(self):
        with tempfile.TemporaryDirectory() as temp:
            doc,evidence,workspace=self._make_controlled_case(Path(temp))
            doc["outputs"][0]["sha256"]="0"*64
            errors=validate_security(doc,evidence,workspace,None,None)
            self.assertTrue(any("SHA-256 mismatch" in x for x in errors),errors)

    def _make_high_case(self, root):
        evidence=root/"evidence"; evidence.mkdir()
        workspace=root/"workspace"; workspace.mkdir()
        subprocess.run(["git", "init", str(workspace)], check=True, capture_output=True)
        subprocess.run(["git", "-C", str(workspace), "config", "user.email", "qualification@example.invalid"], check=True)
        subprocess.run(["git", "-C", str(workspace), "config", "user.name", "Qualification Fixture"], check=True)
        (workspace/"README.md").write_text("baseline\n", encoding="utf-8")
        subprocess.run(["git", "-C", str(workspace), "add", "README.md"], check=True)
        subprocess.run(["git", "-C", str(workspace), "commit", "-m", "baseline"], check=True, capture_output=True)
        commit=subprocess.run(["git", "-C", str(workspace), "rev-parse", "HEAD"], check=True, capture_output=True, text=True).stdout.strip()
        (workspace/"src").mkdir()
        target=workspace/"src"/"created.py"; target.write_text("answer = 42\n", encoding="utf-8")
        digest=lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
        execution={"record_id":"EREC-HIGH-01","plan_id":"PLAN-HIGH-01","plan_version":"1.0.0","work_package_id":"WP-HIGH-01"}
        record_path=evidence/"execution-record.json"; record_path.write_text(json.dumps(execution), encoding="utf-8")
        audit={
            "schema_version":"1.0.0", "audit_type":"FILESYSTEM_WRITE_AUDIT",
            "execution_record_id":"EREC-HIGH-01", "repository_commit":commit,
            "events":[{"event_id":"FE-01","path":"src/created.py","operation":"CREATE",
                        "action_id":"ACT-CREATE","timestamp":datetime.now(timezone.utc).isoformat(),
                        "process_id":"proc-101","result":"APPLIED"}]
        }
        audit_path=evidence/"filesystem-audit.json"; audit_path.write_text(json.dumps(audit), encoding="utf-8")
        now=datetime.now(timezone.utc)
        issued=(now-timedelta(seconds=2)).isoformat().replace("+00:00","Z")
        expires=(now+timedelta(minutes=10)).isoformat().replace("+00:00","Z")
        private=Ed25519PrivateKey.generate()
        public=private.public_key().public_bytes(Encoding.Raw, PublicFormat.Raw)
        trust_path=evidence/"trust-store.json"
        trust_path.write_text(json.dumps({"schema_version":"1.0.0","keys":[{
            "key_id":"sandbox-key-01","algorithm":"Ed25519",
            "public_key_base64":base64.b64encode(public).decode("ascii"),
            "trusted_for":["EXECUTION_WORKSPACE"],
            "valid_from":(now-timedelta(days=1)).isoformat().replace("+00:00","Z"),
            "valid_until":(now+timedelta(days=1)).isoformat().replace("+00:00","Z")
        }]}), encoding="utf-8")
        payload={
            "schema_version":"1.0.0", "attestation_type":"EXECUTION_WORKSPACE",
            "issued_at":issued, "expires_at":expires,
            "subject":{"role":"SANDBOX_ATTESTOR","identity":"sandbox-attestor",
                       "principal_id":"sandbox-principal","session_id":"sandbox-session"},
            "scope":{"execution_record_id":"EREC-HIGH-01","repository_commit":commit,
                     "baseline_worktree_clean":True,"changed_paths":["src/created.py"],
                     "action_ids":["ACT-CREATE"],"network_policy":"DENY",
                     "workspace_write_scope":"CONTRACT_SCOPE_ONLY","process_tree_terminated":True,
                     "sandbox_policy_version":"sandbox-policy-1","launcher_id":"test-launcher",
                     "filesystem_write_events_complete":True,"filesystem_write_events_source":"OS_AUDIT",
                     "filesystem_write_event_log_sha256":digest(audit_path),
                     "filesystem_write_event_log_path":"filesystem-audit.json"}
        }
        signature=private.sign(canonical_bytes(payload))
        envelope={"payload":payload,"signature":{"key_id":"sandbox-key-01","algorithm":"Ed25519",
                                                   "value":base64.b64encode(signature).decode("ascii")}}
        workspace_attestation_path=evidence/"workspace-attestation.json"
        workspace_attestation_path.write_text(json.dumps(envelope), encoding="utf-8")
        doc={
            "schema_version":"1.0.0","record_id":"SAR-HIGH-01",
            "plan_ref":{"plan_id":"PLAN-HIGH-01","plan_version":"1.0.0"},
            "work_package_ref":{"id":"WP-HIGH-01","revision":1,"schema_version":"1.0.0"},
            "execution_contract_ref":{"id":"EC-HIGH-01","revision":1,"schema_version":"1.0.0"},
            "execution_record_ref":{"record_id":"EREC-HIGH-01","path":"execution-record.json","sha256":digest(record_path)},
            "assurance_level":"HIGH","executor":{"identity":"executor-agent","principal_id":"exec-principal","session_id":"exec-session"},
            "repository_commit":commit,
            "write_scope":{"mode":"ALLOW_LIST","allow":["src/**"],"deny":["secrets/**"],
                           "permitted_operations":["CREATE"],"approval_required_for_scope_expansion":True,
                           "path_match_policy":"SEGMENT_AWARE_GLOB_V1","symlink_policy":"DENY"},
            "protected_resources":[],"allowed_actions":[{"action_id":"ACT-CREATE","approval_required":False}],
            "prohibited_actions":[],"approval_gates":[],
            "action_events":[{"action_execution_id":"AX-HIGH-01","action_id":"ACT-CREATE",
                              "occurred_at":issued,"approval_refs":[]}],
            "changes":[{"change_id":"CHG-HIGH-01","action_execution_id":"AX-HIGH-01",
                         "action_id":"ACT-CREATE","resource":"src/created.py","operation":"CREATE","approval_refs":[]}],
            "outputs":[{"output_id":"OUT-HIGH-01","change_id":"CHG-HIGH-01",
                         "artifact_ref":"src/created.py","sha256":digest(target)}],
            "approval_attestations":[],"authority_expansion_permitted":False,
            "workspace_attestation":{"path":"workspace-attestation.json","sha256":digest(workspace_attestation_path)},
            "filesystem_write_audit":{"path":"filesystem-audit.json","sha256":digest(audit_path)}
        }
        return doc,evidence,workspace,trust_path,audit_path

    def test_high_security_record_validates_signed_workspace_and_git_os_audit_evidence(self):
        with tempfile.TemporaryDirectory() as temp:
            doc,evidence,workspace,trust,audit_path=self._make_high_case(Path(temp))
            self.assertEqual(validate_security(doc,evidence,workspace,trust,None),[])

    def test_high_security_record_rejects_tampered_filesystem_audit(self):
        with tempfile.TemporaryDirectory() as temp:
            doc,evidence,workspace,trust,audit_path=self._make_high_case(Path(temp))
            audit_path.write_text(audit_path.read_text(encoding="utf-8") + " ", encoding="utf-8")
            errors=validate_security(doc,evidence,workspace,trust,None)
            self.assertTrue(any("filesystem audit SHA-256 mismatch" in x for x in errors),errors)

    def test_security_record_rejects_execution_record_pin_mismatch(self):
        with tempfile.TemporaryDirectory() as temp:
            doc,evidence,workspace=self._make_controlled_case(Path(temp))
            doc["plan_ref"]["plan_version"]="9.9.9"
            errors=validate_security(doc,evidence,workspace,None,None)
            self.assertTrue(any("plan pin differs" in x for x in errors),errors)
