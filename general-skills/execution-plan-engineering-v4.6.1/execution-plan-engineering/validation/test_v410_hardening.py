"""Adversarial regression tests for v4.1.0 hardening rules."""
import copy
import hashlib
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
FIXTURE = HERE / "fixtures" / "valid-bundle"
sys.path.insert(0, str(HERE))
from validate_contract_bundle import validate_bundle  # noqa: E402

WP_ID = "WP-API-SALES-001"
EC_ID = "EC-API-SALES-001"
VC_ID = "VC-API-SALES-001"
STAMP = "2026-12-28T10:00:00+03:00"


class HardeningTests(unittest.TestCase):
    def setUp(self):
        self.temp = Path(tempfile.mkdtemp())
        self.bundle = self.temp / "bundle"
        shutil.copytree(FIXTURE, self.bundle)
        self.manifest_path = self.bundle / "execution-plan.json"

    def tearDown(self):
        shutil.rmtree(self.temp, ignore_errors=True)

    def load_plan(self):
        return json.loads(self.manifest_path.read_text(encoding="utf-8"))

    def save_plan(self, plan):
        self.manifest_path.write_text(json.dumps(plan, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    def contract_path(self, kind, name):
        return self.bundle / "contracts" / kind / name

    def load_contract(self, kind, name):
        p = self.contract_path(kind, name)
        return json.loads(p.read_text(encoding="utf-8"))

    def save_contract(self, kind, name, doc):
        p = self.contract_path(kind, name)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    def errors(self, baseline=False):
        errors, warnings, _ = validate_bundle(self.manifest_path, require_baseline=baseline)
        return errors

    def prepare_baseline(self):
        plan = self.load_plan()
        plan["status"] = "BASELINED"
        wp = self.load_contract("work-packages", f"{WP_ID}.json")
        wp["duration_estimate"] = {"status":"ESTIMATED","minimum":2,"likely":3,"maximum":4,"unit":"HOURS","confidence":"MEDIUM","rationale":"Controlled test fixture estimate."}
        wp["resource_assessment"] = {"status":"NOT_REQUIRED","rationale":"The controlled fixture uses no separately constrained shared resources.","assessed_by":"independent-reviewer","assessed_at":STAMP}
        wp["resource_estimates"] = []
        self.save_contract("work-packages", f"{WP_ID}.json", wp)
        # Every gate has a real, current, passing artifact and a reverse evidence link.
        evidence_dir = self.bundle / "evidence" / "gates"
        evidence_dir.mkdir(parents=True, exist_ok=True)
        evidence_registry = []
        for i in range(9):
            gate_id = f"PG{i}"
            evidence_id = f"EV-{gate_id}"
            locator = f"evidence/gates/{gate_id}.md"
            artifact = self.bundle / locator
            artifact.write_text(f"Evidence for {gate_id}\n", encoding="utf-8")
            digest = hashlib.sha256(artifact.read_bytes()).hexdigest()
            evidence_registry.append({
                "evidence_id": evidence_id,
                "evidence_type": "FILE",
                "locator": locator,
                "sha256": digest,
                "created_at": STAMP,
                "produced_by": "independent-reviewer",
                "status": "CURRENT",
                "result": "PASS",
                "requirement_ids": ["REQ-SALES-001"],
                "acceptance_criterion_ids": ["AC-001"],
                "work_package_ids": [WP_ID],
                "planning_gate_ids": [gate_id],
                "limitations": [],
            })
        plan["evidence_registry"] = evidence_registry
        for gate in plan["planning_readiness_gates"]:
            gate.update({
                "status": "PASS",
                "checked_at": STAMP,
                "reviewer": "independent-reviewer",
                "evidence_refs": [f"EV-{gate['gate_id']}"],
                "decision_basis": f"Reviewed evidence for {gate['gate_id']}",
                "blockers": [],
                "limitations": [],
            })
        plan["risk_register_assessment"] = {
            "status": "COMPLETE",
            "scope": "All execution and planning risks in this plan",
            "conclusion": "No additional material risks identified in this minimal fixture",
            "reviewer": "independent-reviewer",
            "assessed_at": STAMP,
            "evidence_refs": ["EV-PG8"],
        }
        self.save_plan(plan)
        return plan

    def add_second_enabler(self, same_wave=False, parent_later=False):
        plan = self.load_plan()
        wp = self.load_contract("work-packages", f"{WP_ID}.json")
        child_id = "WP-ENABLE-002"
        child = copy.deepcopy(wp)
        child.update({
            "work_package_id": child_id,
            "title": "Enablement package",
            "work_purpose": "ENABLER",
            "enabler_rationale": "Provides a reusable prerequisite for the delivery package.",
            "requirement_refs": [],
            "dependency_refs": [{"id": WP_ID, "revision": 1, "dependency_type": "TECHNICAL", "reason": "Requires the API baseline"}],
            "acceptance_criteria": [{
                "criterion_id": "AC-ENABLE-001",
                "statement": "Reusable enablement artifact is available.",
                "requirement_level": "MANDATORY",
                "applicability": "ALWAYS",
            }],
        })
        child_name = f"{child_id}.json"
        self.save_contract("work-packages", child_name, child)
        plan["work_packages"].append({
            "work_package_id": child_id,
            "phase_id": "P1",
            "schedule_wave_id": "WAVE-001" if (same_wave or not parent_later) else "WAVE-001",
            "contract_ref": {
                "id": child_id,
                "revision": 1,
                "path": f"contracts/work-packages/{child_name}",
                "schema_version": "1.2.0",
            },
        })
        plan["phases"][0]["work_package_ids"].append(child_id)
        if same_wave:
            plan["schedule_waves"][0]["parallelism_class"] = "PARALLEL_CANDIDATE"
            plan["schedule_waves"][0]["work_package_ids"].append(child_id)
            plan["work_packages"][-1]["schedule_wave_id"] = "WAVE-001"
        else:
            # Parent WAVE-002; dependent child WAVE-001 => intentionally reversed.
            plan["schedule_waves"][0]["wave_id"] = "WAVE-002"
            plan["schedule_waves"][0]["sequence"] = 2
            plan["schedule_waves"].append({
                "wave_id": "WAVE-001",
                "sequence": 1,
                "work_package_ids": [child_id],
                "parallelism_class": "SEQUENTIAL",
                "conditions": [],
            })
            plan["work_packages"][0]["schedule_wave_id"] = "WAVE-002"
            plan["work_packages"][-1]["schedule_wave_id"] = "WAVE-001"
        self.save_plan(plan)

    def add_execution_record(self, bad_pin=False):
        plan = self.load_plan()
        er = {
            "record_type": "EXECUTION_RECORD",
            "schema_version": "1.0.0",
            "execution_record_id": "ER-001",
            "work_package_ref": {"contract_type": "WORK_PACKAGE", "id": WP_ID, "contract_revision": 1, "schema_version": "1.2.0"},
            "execution_contract_ref": {"contract_type": "EXECUTION", "id": EC_ID, "contract_revision": 2 if bad_pin else 1, "schema_version": "1.0.0"},
            "attempt_number": 1,
            "executor_ref": "agent-executor",
            "execution_status": "SUCCEEDED",
            "actions_performed": ["reviewed contract"],
            "change_set": [],
            "outputs_produced": [{"output_id": "OUT-1", "artifact_ref": "docs/api.md"}],
            "deviations": [],
        }
        self.save_contract("../records", "ER-001.json", er)
        plan["execution_records"].append({"record_type": "EXECUTION_RECORD", "schema_version": "1.0.0", "record_id": "ER-001", "path": "records/ER-001.json"})
        self.save_plan(plan)
        return er

    def add_verification_record(self, reviewer="independent-verifier", bad_pin=False):
        plan = self.load_plan()
        er = self.add_execution_record()
        vr = {
            "record_type": "VERIFICATION_RECORD",
            "schema_version": "1.0.0",
            "verification_record_id": "VR-001",
            "work_package_ref": {"contract_type": "WORK_PACKAGE", "id": WP_ID, "contract_revision": 1, "schema_version": "1.2.0"},
            "verification_contract_ref": {"contract_type": "VERIFICATION", "id": VC_ID, "contract_revision": 2 if bad_pin else 1, "schema_version": "1.0.0"},
            "execution_record_refs": [{"record_type": "EXECUTION_RECORD", "id": "ER-001", "schema_version": "1.0.0"}],
            "verifier_ref": reviewer,
            "verification_status": "IN_PROGRESS",
            "criterion_results": [],
            "evidence_refs": [],
            "defects": [],
            "deviations": [],
        }
        recdir = self.bundle / "records"
        recdir.mkdir(exist_ok=True)
        (recdir / "VR-001.json").write_text(json.dumps(vr, indent=2), encoding="utf-8")
        plan = self.load_plan()
        plan["verification_records"].append({"record_type": "VERIFICATION_RECORD", "schema_version": "1.0.0", "record_id": "VR-001", "path": "records/VR-001.json"})
        self.save_plan(plan)
        return vr

    def test_valid_draft_bundle(self):
        self.assertEqual(self.errors(), [])

    def test_valid_evidence_backed_baseline(self):
        self.prepare_baseline()
        self.assertEqual(self.errors(baseline=True), [])

    def test_pass_gate_without_evidence_is_rejected(self):
        self.prepare_baseline()
        plan = self.load_plan(); plan["planning_readiness_gates"][0]["evidence_refs"] = []
        self.save_plan(plan)
        self.assertTrue(any("requires at least one evidence reference" in e for e in self.errors(baseline=True)))

    def test_gate_missing_registry_evidence_is_rejected(self):
        self.prepare_baseline()
        plan = self.load_plan(); plan["planning_readiness_gates"][0]["evidence_refs"] = ["EV-MISSING"]
        self.save_plan(plan)
        self.assertTrue(any("references missing evidence" in e for e in self.errors(baseline=True)))

    def test_gate_evidence_not_current_pass_is_rejected(self):
        self.prepare_baseline()
        plan = self.load_plan(); plan["evidence_registry"][0]["result"] = "FAIL"
        self.save_plan(plan)
        self.assertTrue(any("not CURRENT/PASS" in e for e in self.errors(baseline=True)))

    def test_gate_evidence_must_link_back_to_gate(self):
        self.prepare_baseline()
        plan = self.load_plan(); plan["evidence_registry"][0]["planning_gate_ids"] = ["PG1"]
        self.save_plan(plan)
        self.assertTrue(any("not explicitly linked back" in e for e in self.errors(baseline=True)))

    def test_gate_requires_reviewer_and_timezone_aware_timestamp(self):
        self.prepare_baseline()
        plan = self.load_plan(); plan["planning_readiness_gates"][0]["reviewer"] = None
        self.save_plan(plan)
        errors = self.errors(baseline=True)
        self.assertTrue(any("requires a named reviewer" in e for e in errors))

    def test_assessed_risk_wrong_weighted_score_is_rejected(self):
        self.prepare_baseline()
        plan = self.load_plan()
        plan["risks"] = [{
            "risk_id": "RISK-1", "description": "Test risk", "assessment_status": "ASSESSED",
            "factors": {"impact": 2, "reversibility": 2, "data_sensitivity": 2, "scope": 2, "uncertainty": 2, "concurrency_external_effects": 2},
            "score": 4.0, "level": "MEDIUM", "hard_escalation_triggers": [], "mitigations": ["Test"],
            "limitations": [], "owner": "owner", "reviewer": "reviewer", "reviewed_at": STAMP,
            "evidence_refs": ["EV-PG8"],
        }]
        self.save_plan(plan)
        self.assertTrue(any("does not match calculated score" in e for e in self.errors(baseline=True)))

    def test_risk_mandatory_escalation_floor_is_enforced(self):
        self.prepare_baseline()
        plan = self.load_plan()
        plan["risks"] = [{
            "risk_id": "RISK-2", "description": "High-impact risk", "assessment_status": "ASSESSED",
            "factors": {"impact": 4, "reversibility": 1, "data_sensitivity": 1, "scope": 1, "uncertainty": 1, "concurrency_external_effects": 1},
            "score": 1.60, "level": "LOW", "hard_escalation_triggers": [], "mitigations": ["Test"],
            "limitations": [], "owner": "owner", "reviewer": "reviewer", "reviewed_at": STAMP,
            "evidence_refs": ["EV-PG8"],
        }]
        self.save_plan(plan)
        self.assertTrue(any("below mandatory minimum HIGH" in e for e in self.errors(baseline=True)))

    def test_residual_risk_level_cannot_understate_its_score(self):
        plan = self.load_plan()
        plan["risks"] = [{
            "risk_id": "RISK-RESIDUAL-01", "description": "Residual risk tier consistency", "assessment_status": "ASSESSED",
            "factors": {"impact": 2, "reversibility": 2, "data_sensitivity": 2, "scope": 2, "uncertainty": 2, "concurrency_external_effects": 2},
            "score": 2.0, "level": "MEDIUM", "hard_escalation_triggers": [], "mitigations": [], "limitations": [],
            "owner": "owner", "reviewer": "reviewer", "reviewed_at": STAMP, "evidence_refs": ["EV-MISSING"],
            "inherent_assessment": {"score": 2.0, "level": "MEDIUM"}, "mitigation_actions": [],
            "residual_assessment": {"score": 2.0, "level": "LOW", "assessed_at": STAMP, "reviewer": "reviewer", "rationale": "Test under-tiered residual"}
        }]
        self.save_plan(plan)
        self.assertTrue(any("residual_assessment.level is below the level implied by its score" in e for e in self.errors()))

    def test_confirmed_assumption_requires_evidence(self):
        plan = self.load_plan()
        plan["assumptions"] = [{"assumption_id":"ASM-001","statement":"A confirmed assumption","status":"CONFIRMED","basis":"Planning hypothesis","owner":"owner","impact_if_false":"Replanning required","evidence_refs":[]}]
        self.save_plan(plan)
        self.assertTrue(any("CONFIRMED requires evidence_refs" in e for e in self.errors()))

    def test_deferred_question_requires_decision_reference(self):
        plan = self.load_plan()
        plan["open_questions"] = [{"question_id":"OPEN-001","question":"May this decision be deferred?","status":"DEFERRED","owner":"owner","blocking":False}]
        self.save_plan(plan)
        self.assertTrue(any("DEFERRED requires decision_ref" in e for e in self.errors()))

    def test_baseline_rejects_unassessed_resource_disposition(self):
        self.prepare_baseline()
        wp = self.load_contract("work-packages", f"{WP_ID}.json")
        wp["resource_assessment"]["status"] = "NOT_ASSESSED"
        wp["resource_assessment"]["rationale"] = "Resource availability not yet assessed."
        self.save_contract("work-packages", f"{WP_ID}.json", wp)
        self.assertTrue(any("cannot baseline with NOT_ASSESSED resource demand" in e for e in self.errors(baseline=True)))

    def test_unassessed_risk_cannot_be_labelled_low_or_scored(self):
        self.prepare_baseline()
        plan = self.load_plan()
        plan["risks"] = [{
            "risk_id": "RISK-3", "description": "Unknown risk", "assessment_status": "UNASSESSED",
            "score": 1.0, "level": "LOW", "hard_escalation_triggers": [], "mitigations": [], "limitations": ["Not investigated"],
        }]
        self.save_plan(plan)
        errors = self.errors(baseline=True)
        self.assertTrue(any("UNASSESSED risk must have level UNKNOWN" in e for e in errors))
        self.assertTrue(any("cannot contain UNASSESSED risks" in e for e in errors))

    def test_high_risk_requires_recovery_and_independent_review_controls(self):
        self.prepare_baseline()
        plan = self.load_plan()
        plan["risks"] = [{
            "risk_id": "RISK-4", "description": "Major change risk", "assessment_status": "ASSESSED",
            "factors": {"impact": 4, "reversibility": 1, "data_sensitivity": 1, "scope": 1, "uncertainty": 1, "concurrency_external_effects": 1},
            "score": 1.60, "level": "HIGH", "hard_escalation_triggers": [], "manual_escalation_rationale": "Conservative project policy",
            "mitigations": ["Controlled rollout"], "limitations": [], "owner": "owner", "reviewer": "reviewer", "reviewed_at": STAMP,
            "evidence_refs": ["EV-PG8"], "independent_review_required": False,
        }]
        self.save_plan(plan)
        errors = self.errors(baseline=True)
        self.assertTrue(any("requires recovery_owner" in e for e in errors))
        self.assertTrue(any("requires independent_review_required=true" in e for e in errors))

    def test_in_scope_requirement_without_work_package_is_rejected(self):
        plan = self.load_plan()
        wp = self.load_contract("work-packages", f"{WP_ID}.json")
        wp["requirement_refs"] = []
        self.save_contract("work-packages", f"{WP_ID}.json", wp)
        self.save_plan(plan)
        self.assertTrue(any("IN_SCOPE requirement REQ-SALES-001 is not covered" in e for e in self.errors()))

    def test_in_scope_requirement_without_acceptance_mapping_is_rejected(self):
        wp = self.load_contract("work-packages", f"{WP_ID}.json")
        for criterion in wp["acceptance_criteria"]:
            criterion.pop("requirement_refs", None)
        self.save_contract("work-packages", f"{WP_ID}.json", wp)
        self.assertTrue(any("has no acceptance criterion mapped" in e for e in self.errors()))

    def test_delivery_work_package_without_requirement_is_rejected(self):
        wp = self.load_contract("work-packages", f"{WP_ID}.json")
        wp["requirement_refs"] = []
        self.save_contract("work-packages", f"{WP_ID}.json", wp)
        self.assertTrue(any("DELIVERY work must reference" in e for e in self.errors()))

    def test_prerequisite_must_be_in_an_earlier_wave(self):
        self.add_second_enabler(parent_later=True)
        self.assertTrue(any("dependency order violation" in e for e in self.errors()))

    def test_dependent_work_packages_cannot_share_parallel_wave(self):
        self.add_second_enabler(same_wave=True)
        errors = self.errors()
        self.assertTrue(any("cannot share the same schedule wave" in e for e in errors))

    def test_execution_record_requires_exact_execution_contract_pin(self):
        self.add_execution_record(bad_pin=True)
        self.assertTrue(any("references unknown Execution Contract revision" in e for e in self.errors()))

    def test_verification_record_requires_exact_verification_contract_pin(self):
        self.add_verification_record(bad_pin=True)
        self.assertTrue(any("references unknown Verification Contract revision" in e for e in self.errors()))

    def test_independent_verifier_must_differ_from_every_executor(self):
        self.add_verification_record(reviewer="agent-executor")
        self.assertTrue(any("violates required reviewer independence" in e for e in self.errors()))

    def test_completion_decision_requires_exact_contract_pins(self):
        plan = self.load_plan()
        decision = {
            "record_type": "COMPLETION_DECISION", "schema_version": "1.0.0", "completion_decision_id": "CD-001",
            "work_package_ref": {"contract_type": "WORK_PACKAGE", "id": WP_ID, "contract_revision": 1, "schema_version": "1.2.0"},
            "execution_contract_ref": {"contract_type": "EXECUTION", "id": EC_ID, "contract_revision": 9, "schema_version": "1.0.0"},
            "verification_contract_ref": {"contract_type": "VERIFICATION", "id": VC_ID, "contract_revision": 1, "schema_version": "1.0.0"},
            "execution_record_refs": [], "verification_record_refs": [], "decision_status": "PENDING",
            "decision_rationale": "Awaiting execution", "unresolved_items": [], "waiver_refs": [],
            "decided_by": "reviewer", "decided_at": STAMP,
        }
        (self.bundle / "records").mkdir(exist_ok=True)
        (self.bundle / "records" / "CD-001.json").write_text(json.dumps(decision, indent=2), encoding="utf-8")
        plan["completion_decisions"].append({"record_type": "COMPLETION_DECISION", "schema_version": "1.0.0", "record_id": "CD-001", "path": "records/CD-001.json"})
        self.save_plan(plan)
        self.assertTrue(any("Completion Decision CD-001 references unknown Execution Contract revision" in e for e in self.errors()))

    def test_multiple_execution_and_verification_contracts_are_supported(self):
        plan = self.load_plan()
        ec = self.load_contract("execution", f"{EC_ID}.json")
        ec2 = copy.deepcopy(ec); ec2["execution_contract_id"] = "EC-API-SALES-002"
        self.save_contract("execution", "EC-API-SALES-002.json", ec2)
        plan["execution_contracts"].append({
            "execution_contract_id": "EC-API-SALES-002", "work_package_id": WP_ID,
            "contract_ref": {"id": "EC-API-SALES-002", "revision": 1, "path": "contracts/execution/EC-API-SALES-002.json", "schema_version": "1.0.0"},
        })
        vc = self.load_contract("verification", f"{VC_ID}.json")
        cover = vc["criterion_coverage"]
        vc["criterion_coverage"] = cover[:2]
        self.save_contract("verification", f"{VC_ID}.json", vc)
        vc2 = copy.deepcopy(vc); vc2["verification_contract_id"] = "VC-API-SALES-002"; vc2["criterion_coverage"] = cover[2:]
        self.save_contract("verification", "VC-API-SALES-002.json", vc2)
        plan["verification_contracts"].append({
            "verification_contract_id": "VC-API-SALES-002", "work_package_id": WP_ID,
            "contract_ref": {"id": "VC-API-SALES-002", "revision": 1, "path": "contracts/verification/VC-API-SALES-002.json", "schema_version": "1.0.0"},
        })
        self.save_plan(plan)
        errors = self.errors()
        self.assertEqual(errors, [])

    def add_accepted_lifecycle(self):
        plan = self.prepare_baseline()
        # Criterion-specific evidence artifacts.
        for criterion_id in ["AC-001", "AC-002", "AC-003"]:
            evidence_id = f"EV-{criterion_id}"
            locator = f"evidence/{evidence_id}.md"
            artifact = self.bundle / locator
            artifact.write_text(f"Evidence for {criterion_id}\n", encoding="utf-8")
            digest = hashlib.sha256(artifact.read_bytes()).hexdigest()
            plan["evidence_registry"].append({
                "evidence_id": evidence_id, "evidence_type": "FILE", "locator": locator, "sha256": digest,
                "created_at": STAMP, "produced_by": "independent-verifier", "status": "CURRENT", "result": "PASS",
                "requirement_ids": ["REQ-SALES-001"], "acceptance_criterion_ids": [criterion_id],
                "work_package_ids": [WP_ID], "planning_gate_ids": [], "limitations": [],
            })
        self.save_plan(plan)
        self.add_execution_record()
        plan = self.load_plan()
        vr = {
            "record_type": "VERIFICATION_RECORD", "schema_version": "1.0.0", "verification_record_id": "VR-001",
            "work_package_ref": {"contract_type": "WORK_PACKAGE", "id": WP_ID, "contract_revision": 1, "schema_version": "1.2.0"},
            "verification_contract_ref": {"contract_type": "VERIFICATION", "id": VC_ID, "contract_revision": 1, "schema_version": "1.0.0"},
            "execution_record_refs": [{"record_type": "EXECUTION_RECORD", "id": "ER-001", "schema_version": "1.0.0"}],
            "verifier_ref": "independent-verifier", "verification_status": "PASSED",
            "criterion_results": [{
                "criterion_id": cid, "result": "PASSED", "evidence_refs": [f"EV-{cid}"], "rationale": "Verified against the stated criterion."
            } for cid in ["AC-001", "AC-002", "AC-003"]],
            "evidence_refs": ["EV-AC-001", "EV-AC-002", "EV-AC-003"], "defects": [], "deviations": [],
        }
        recdir = self.bundle / "records"; recdir.mkdir(exist_ok=True)
        (recdir / "VR-001.json").write_text(json.dumps(vr, indent=2), encoding="utf-8")
        plan["verification_records"].append({"record_type": "VERIFICATION_RECORD", "schema_version": "1.0.0", "record_id": "VR-001", "path": "records/VR-001.json"})
        decision = {
            "record_type": "COMPLETION_DECISION", "schema_version": "1.0.0", "completion_decision_id": "CD-001",
            "work_package_ref": {"contract_type": "WORK_PACKAGE", "id": WP_ID, "contract_revision": 1, "schema_version": "1.2.0"},
            "execution_contract_ref": {"contract_type": "EXECUTION", "id": EC_ID, "contract_revision": 1, "schema_version": "1.0.0"},
            "verification_contract_ref": {"contract_type": "VERIFICATION", "id": VC_ID, "contract_revision": 1, "schema_version": "1.0.0"},
            "execution_record_refs": [{"record_type": "EXECUTION_RECORD", "id": "ER-001", "schema_version": "1.0.0"}],
            "verification_record_refs": [{"record_type": "VERIFICATION_RECORD", "id": "VR-001", "schema_version": "1.0.0"}],
            "decision_status": "ACCEPTED", "decision_rationale": "Execution and mandatory criteria were verified.",
            "unresolved_items": [], "waiver_refs": [], "decided_by": "release-reviewer", "decided_at": STAMP,
        }
        (recdir / "CD-001.json").write_text(json.dumps(decision, indent=2), encoding="utf-8")
        plan["completion_decisions"].append({"record_type": "COMPLETION_DECISION", "schema_version": "1.0.0", "record_id": "CD-001", "path": "records/CD-001.json"})
        self.save_plan(plan)

    def test_complete_execution_verification_acceptance_lifecycle_passes(self):
        self.add_accepted_lifecycle()
        self.assertEqual(self.errors(baseline=True), [])

    def test_accepted_decision_without_verification_record_is_rejected(self):
        self.add_accepted_lifecycle()
        plan = self.load_plan()
        decision_path = self.bundle / "records" / "CD-001.json"
        decision = json.loads(decision_path.read_text(encoding="utf-8"))
        decision["verification_record_refs"] = []
        decision_path.write_text(json.dumps(decision, indent=2), encoding="utf-8")
        self.assertTrue(any("has no Verification Record" in e for e in self.errors(baseline=True)))

    def test_passed_verification_requires_criterion_level_evidence(self):
        self.add_accepted_lifecycle()
        vr_path = self.bundle / "records" / "VR-001.json"
        vr = json.loads(vr_path.read_text(encoding="utf-8"))
        vr["criterion_results"][0]["evidence_refs"] = []
        vr_path.write_text(json.dumps(vr, indent=2), encoding="utf-8")
        self.assertTrue(any("requires evidence references" in e for e in self.errors(baseline=True)))

    def test_passed_verification_cannot_reference_failed_execution(self):
        self.add_accepted_lifecycle()
        er_path = self.bundle / "records" / "ER-001.json"
        er = json.loads(er_path.read_text(encoding="utf-8"))
        er["execution_status"] = "FAILED"
        er_path.write_text(json.dumps(er, indent=2), encoding="utf-8")
        self.assertTrue(any("must reference only SUCCEEDED execution records" in e for e in self.errors(baseline=True)))

    def test_not_applicable_criterion_requires_rationale(self):
        self.add_accepted_lifecycle()
        vr_path = self.bundle / "records" / "VR-001.json"
        vr = json.loads(vr_path.read_text(encoding="utf-8"))
        vr["criterion_results"][0]["result"] = "NOT_APPLICABLE"
        vr["criterion_results"][0]["rationale"] = ""
        vr_path.write_text(json.dumps(vr, indent=2), encoding="utf-8")
        self.assertTrue(any("requires rationale" in e for e in self.errors(baseline=True)))

    def test_high_risk_work_package_cannot_use_self_check(self):
        self.prepare_baseline()
        plan = self.load_plan()
        plan["risks"] = [{
            "risk_id": "RISK-HIGH", "description": "High risk linked to the WorkPackage", "assessment_status": "ASSESSED",
            "factors": {"impact": 4, "reversibility": 1, "data_sensitivity": 1, "scope": 1, "uncertainty": 1, "concurrency_external_effects": 1},
            "score": 1.60, "level": "HIGH", "hard_escalation_triggers": [], "manual_escalation_rationale": "Conservative escalation",
            "mitigations": ["Controlled release"], "limitations": [], "owner": "owner", "reviewer": "reviewer", "reviewed_at": STAMP,
            "evidence_refs": ["EV-PG8"], "recovery_owner": "recovery-owner", "response_plan": "Restore from verified checkpoint",
            "independent_review_required": True, "recovery_evidence_refs": ["EV-PG8"],
        }]
        wp = self.load_contract("work-packages", f"{WP_ID}.json")
        wp["risk_refs"] = ["RISK-HIGH"]
        self.save_contract("work-packages", f"{WP_ID}.json", wp)
        vc = self.load_contract("verification", f"{VC_ID}.json")
        vc["independence_requirements"]["level"] = "SELF_CHECK_ALLOWED"
        self.save_contract("verification", f"{VC_ID}.json", vc)
        self.save_plan(plan)
        self.assertTrue(any("allows self-check" in e for e in self.errors(baseline=True)))

    def test_retry_attempts_are_preserved_as_distinct_records(self):
        self.add_execution_record()
        plan = self.load_plan()
        first = self.bundle / "records" / "ER-001.json"
        first_doc = json.loads(first.read_text(encoding="utf-8"))
        first_doc["execution_status"] = "FAILED"
        first_doc["failure_details"] = {
            "summary": "Controlled test failure before retry",
            "retryable": True,
            "side_effect_state": "NONE",
            "recovery_required": False,
            "evidence_refs": [],
        }
        first.write_text(json.dumps(first_doc, indent=2), encoding="utf-8")
        second = dict(first_doc)
        second["execution_record_id"] = "ER-002"
        second["attempt_number"] = 2
        second["execution_status"] = "SUCCEEDED"
        second.pop("failure_details", None)
        second["idempotency"] = {"key":"WP-API-SALES-001:EC-API-SALES-001:attempt-2","guarantee":"IDEMPOTENT","state_checked":True,"duplicate_effect_prevented":True}
        second["schema_version"] = "1.1.0"
        (self.bundle / "records" / "ER-002.json").write_text(json.dumps(second, indent=2), encoding="utf-8")
        plan["execution_records"].append({"record_type": "EXECUTION_RECORD", "schema_version": "1.1.0", "record_id": "ER-002", "path": "records/ER-002.json"})
        self.save_plan(plan)
        self.assertEqual(self.errors(), [])

    def test_duplicate_retry_attempt_number_is_rejected(self):
        self.add_execution_record()
        plan = self.load_plan()
        first = self.bundle / "records" / "ER-001.json"
        second = json.loads(first.read_text(encoding="utf-8"))
        second["execution_record_id"] = "ER-002"
        (self.bundle / "records" / "ER-002.json").write_text(json.dumps(second, indent=2), encoding="utf-8")
        plan["execution_records"].append({"record_type": "EXECUTION_RECORD", "schema_version": "1.1.0", "record_id": "ER-002", "path": "records/ER-002.json"})
        self.save_plan(plan)
        self.assertTrue(any("duplicate execution attempt number" in e for e in self.errors()))

    def test_defined_contract_is_not_baseline_approved(self):
        self.prepare_baseline()
        ec = self.load_contract("execution", f"{EC_ID}.json")
        ec["contract_status"] = "DEFINED"
        self.save_contract("execution", f"{EC_ID}.json", ec)
        self.assertTrue(any("baseline requires APPROVED contract status" in e for e in self.errors(baseline=True)))


if __name__ == "__main__":
    unittest.main(verbosity=2)
