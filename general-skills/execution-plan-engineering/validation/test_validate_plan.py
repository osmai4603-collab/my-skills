from __future__ import annotations

import copy
import json
import unittest
from pathlib import Path

from validate_plan import PlanValidator, calculate_risk_score, validate_manifest_schema

FIXTURE = Path(__file__).parent / "fixtures" / "valid-minimal-plan.json"


def load_plan():
    return json.loads(FIXTURE.read_text(encoding="utf-8"))


def add_second_task(plan):
    req = plan["requirements"][0]
    req["work_package_ids"].append("P1-02")
    req["acceptance_criterion_ids"].append("AC-002")
    phase = plan["phases"][0]
    phase["work_package_ids"].append("P1-02")
    task = copy.deepcopy(plan["work_packages"][0])
    task["work_package_id"] = "P1-02"
    task["title"] = "Verify demo capability"
    task["problem"] = "The delivered capability needs independent verification."
    task["objective"] = "Verify the capability against its acceptance criteria."
    task["depends_on"] = [{"work_package_id": "P1-01", "type": "TECHNICAL", "reason": "Verification needs the implementation", "completion_condition": "Implementation task is complete"}]
    task["acceptance_criteria"][0]["criterion_id"] = "AC-002"
    task["acceptance_criteria"][0]["statement"] = "The verification report records a pass."
    task["status"] = "NOT_STARTED"
    plan["work_packages"].append(task)
    return task


class PlanValidatorTests(unittest.TestCase):
    def test_valid_baseline_plan_passes(self):
        errors, warnings = PlanValidator(load_plan(), require_baseline=True).validate()
        self.assertEqual(errors, [])
        self.assertEqual(warnings, [])

    def test_missing_requirement_mapping_fails(self):
        plan = load_plan()
        plan["requirements"][0]["work_package_ids"] = []
        errors, _ = PlanValidator(plan, require_baseline=True).validate()
        self.assertTrue(any("has no linked task" in error for error in errors))

    def test_unknown_dependency_fails(self):
        plan = load_plan()
        plan["work_packages"][0]["depends_on"] = [{"work_package_id": "P9-99", "type": "TECHNICAL", "reason": "Unknown dependency fixture", "completion_condition": "Task complete"}]
        errors, _ = PlanValidator(plan, require_baseline=True).validate()
        self.assertTrue(any("depends on unknown task" in error for error in errors))

    def test_dependency_cycle_fails(self):
        plan = load_plan()
        add_second_task(plan)
        plan["work_packages"][0]["depends_on"] = [{"work_package_id": "P1-02", "type": "TECHNICAL", "reason": "Cycle fixture", "completion_condition": "Task complete"}]
        plan["schedule_waves"] = [
            {"wave_id": "WAVE-001", "work_package_ids": ["P1-01"], "execution_mode": "SINGLE"},
            {"wave_id": "WAVE-002", "work_package_ids": ["P1-02"], "execution_mode": "SINGLE"}
        ]
        errors, _ = PlanValidator(plan, require_baseline=True).validate()
        self.assertTrue(any("contains a cycle" in error for error in errors))

    def test_wave_order_must_respect_dependency(self):
        plan = load_plan()
        add_second_task(plan)
        plan["schedule_waves"] = [
            {"wave_id": "WAVE-001", "work_package_ids": ["P1-02"], "execution_mode": "SINGLE"},
            {"wave_id": "WAVE-002", "work_package_ids": ["P1-01"], "execution_mode": "SINGLE"}
        ]
        errors, _ = PlanValidator(plan, require_baseline=True).validate()
        self.assertTrue(any("schedule order violation" in error for error in errors))

    def test_parallel_wave_requires_review(self):
        plan = load_plan()
        add_second_task(plan)
        plan["work_packages"][0]["parallel_classification"] = "PARALLEL_CANDIDATE"
        plan["work_packages"][1]["parallel_classification"] = "PARALLEL_CANDIDATE"
        plan["work_packages"][1]["owned_paths"] = ["src/second/"]
        plan["work_packages"][1]["depends_on"] = []
        plan["schedule_waves"] = [
            {
                "wave_id": "WAVE-001",
                "work_package_ids": ["P1-01", "P1-02"],
                "execution_mode": "PARALLEL",
                "parallel_assessment": {"status": "NOT_REVIEWED", "reviewed_domains": []}
            }
        ]
        errors, _ = PlanValidator(plan, require_baseline=True).validate()
        self.assertTrue(any("requires parallel_assessment.status='REVIEWED'" in error for error in errors))

    def test_out_of_scope_requires_approval_reference(self):
        plan = load_plan()
        req = plan["requirements"][0]
        req["scope"] = "OUT_OF_SCOPE_APPROVED"
        req["work_package_ids"] = []
        req["acceptance_criterion_ids"] = []
        errors, _ = PlanValidator(plan, require_baseline=True).validate()
        self.assertTrue(any("needs disposition_reason and approval_reference" in error for error in errors))

    def test_partially_reviewed_source_blocks_baseline(self):
        plan = load_plan()
        plan["sources"][0]["review_status"] = "PARTIALLY_REVIEWED"
        errors, _ = PlanValidator(plan, require_baseline=True).validate()
        self.assertTrue(any("is not fully reviewed; baseline blocked" in error for error in errors))

    def test_phase_self_dependency_fails(self):
        plan = load_plan()
        plan["phases"][0]["depends_on_phase_ids"] = ["P1"]
        errors, _ = PlanValidator(plan, require_baseline=True).validate()
        self.assertTrue(any("phase P1 cannot depend on itself" in error for error in errors))

    def test_duplicate_wave_assignment_fails(self):
        plan = load_plan()
        plan["schedule_waves"].append({
            "wave_id": "WAVE-002", "work_package_ids": ["P1-01"], "execution_mode": "SINGLE"
        })
        errors, _ = PlanValidator(plan, require_baseline=True).validate()
        self.assertTrue(any("appears in more than one schedule wave" in error for error in errors))

    def test_well_reviewed_parallel_wave_passes_planning_checks(self):
        plan = load_plan()
        add_second_task(plan)
        plan["work_packages"][0]["parallel_classification"] = "PARALLEL_CANDIDATE"
        plan["work_packages"][1]["parallel_classification"] = "PARALLEL_CANDIDATE"
        plan["work_packages"][1]["owned_paths"] = ["src/second/"]
        plan["work_packages"][1]["depends_on"] = []
        plan["schedule_waves"] = [{
            "wave_id": "WAVE-001",
            "work_package_ids": ["P1-01", "P1-02"],
            "execution_mode": "PARALLEL",
            "max_concurrency": 2,
            "parallel_assessment": {
                "status": "REVIEWED",
                "reviewed_domains": ["paths", "modules", "contracts", "data", "configuration", "shared_resources", "integration"],
                "conflict_resolution": "Tasks have separate write ownership and a shared integration owner"
            },
            "integration_owner": "Integrator"
        }]
        errors, warnings = PlanValidator(plan, require_baseline=True).validate()
        self.assertEqual(errors, [])
        self.assertEqual(warnings, [])


    def test_conditional_parallel_task_requires_conditions(self):
        plan = load_plan()
        add_second_task(plan)
        plan["work_packages"][0]["parallel_classification"] = "PARALLEL_CANDIDATE"
        plan["work_packages"][1]["parallel_classification"] = "PARALLEL_CONDITIONAL"
        plan["work_packages"][1]["depends_on"] = []
        plan["schedule_waves"] = [{
            "wave_id": "WAVE-001",
            "work_package_ids": ["P1-01", "P1-02"],
            "execution_mode": "PARALLEL",
            "parallel_assessment": {
                "status": "REVIEWED",
                "reviewed_domains": ["paths", "modules", "contracts", "data", "configuration", "shared_resources", "integration"],
                "conflict_resolution": "Separate ownership and integration review"
            },
            "integration_owner": "Integrator"
        }]
        errors, _ = PlanValidator(plan, require_baseline=True).validate()
        self.assertTrue(any("must list parallel_conditions" in error for error in errors))

    def test_done_task_requires_evidence_and_verified_criteria(self):
        plan = load_plan()
        plan["work_packages"][0]["status"] = "DONE"
        errors, _ = PlanValidator(plan, require_baseline=True).validate()
        self.assertTrue(any("verified_acceptance_criterion_ids must exactly match its acceptance criteria" in error for error in errors))
        self.assertTrue(any("must include completion_evidence_refs" in error for error in errors))

    def test_unresolved_requirement_blocks_baseline(self):
        plan = load_plan()
        plan["requirements"][0]["scope"] = "UNRESOLVED"
        errors, _ = PlanValidator(plan, require_baseline=True).validate()
        self.assertTrue(any("remains UNRESOLVED" in error for error in errors))


    def test_json_schema_rejects_empty_title(self):
        plan = load_plan()
        plan["title"] = ""
        errors = validate_manifest_schema(plan, Path(__file__).resolve().parents[1])
        self.assertTrue(any("title" in error for error in errors))

    def test_json_schema_rejects_malformed_plan_version(self):
        plan = load_plan()
        plan["plan_version"] = "v1"
        errors = validate_manifest_schema(plan, Path(__file__).resolve().parents[1])
        self.assertTrue(any("plan_version" in error for error in errors))

    def test_json_schema_requires_phase_entry_and_exit_criteria(self):
        plan = load_plan()
        del plan["phases"][0]["entry_criteria"]
        errors = validate_manifest_schema(plan, Path(__file__).resolve().parents[1])
        self.assertTrue(any("entry_criteria" in error for error in errors))

    def test_json_schema_rejects_windows_drive_and_backslash_evidence_paths(self):
        root = Path(__file__).resolve().parents[1]
        for locator in ("C:/private/evidence.md", "evidence\\private.md"):
            plan = load_plan()
            plan["evidence_registry"][0]["locator"] = locator
            errors = validate_manifest_schema(plan, root)
            self.assertTrue(errors, f"expected schema to reject {locator!r}")

    def test_json_schema_requires_task_dependencies(self):
        plan = load_plan()
        del plan["work_packages"][0]["depends_on"]
        errors = validate_manifest_schema(plan, Path(__file__).resolve().parents[1])
        self.assertTrue(any("depends_on" in error for error in errors))

    def test_require_baseline_blocks_unresolved_draft_requirement(self):
        plan = load_plan()
        plan["status"] = "DRAFT"
        plan["requirements"][0]["scope"] = "UNRESOLVED"
        errors, _ = PlanValidator(plan, require_baseline=True).validate()
        self.assertTrue(any("remains UNRESOLVED" in error for error in errors))

    def test_missing_evidence_artifact_fails_strict_evidence_check(self):
        plan = load_plan()
        plan["evidence_registry"][0]["locator"] = "evidence/missing-proof.md"
        validator = PlanValidator(plan, require_baseline=True)
        validator.validate()
        validator.validate_evidence_files(validator.validate_evidence_registry(), FIXTURE.parent)
        self.assertTrue(any("artifact does not exist" in error for error in validator.errors))

    def test_current_fail_evidence_must_still_resolve_to_an_existing_artifact(self):
        plan = load_plan()
        plan["evidence_registry"][0]["result"] = "FAIL"
        plan["evidence_registry"][0]["locator"] = "evidence/missing-failed-run.md"
        validator = PlanValidator(plan, require_baseline=True)
        validator.validate()
        validator.validate_evidence_files(validator.validate_evidence_registry(), FIXTURE.parent)
        self.assertTrue(any("artifact does not exist" in error for error in validator.errors))

    def test_windows_absolute_evidence_path_is_rejected(self):
        plan = load_plan()
        plan["evidence_registry"][0]["locator"] = "C:/private/evidence.md"
        validator = PlanValidator(plan, require_baseline=True)
        validator.validate()
        validator.validate_evidence_files(validator.validate_evidence_registry(), FIXTURE.parent)
        self.assertTrue(any("portable relative path" in error for error in validator.errors))

    def test_manual_upward_risk_escalation_requires_a_rationale(self):
        plan = load_plan()
        plan["risks"] = [{
            "risk_id": "RISK-001", "description": "Conservative review escalation", "category": "OPERATIONAL",
            "assessment_status": "ASSESSED",
            "factors": {"impact": 1, "reversibility": 1, "data_sensitivity": 1, "scope": 1, "uncertainty": 1, "concurrency_external_effects": 1},
            "weighted_score": 1.0, "level": "MEDIUM", "hard_escalation_triggers": [],
            "mitigations": ["Conservative handling"], "owner": "Risk owner",
            "reviewed_at": "2026-12-18T00:00:00Z", "limitations": []
        }]
        errors, _ = PlanValidator(plan).validate()
        self.assertTrue(any("manual_escalation_rationale is required" in error for error in errors))
        plan["risks"][0]["manual_escalation_rationale"] = "Reviewer raised the level due to an unmodeled operational dependency."
        errors, _ = PlanValidator(plan).validate()
        self.assertFalse(any("manual_escalation_rationale is required" in error for error in errors))
        self.assertFalse(any("cannot be lower than calculated level" in error for error in errors))

    def test_risk_score_hard_escalation_is_not_averaged_away(self):
        factors = {
            "impact": 5, "reversibility": 2, "data_sensitivity": 1,
            "scope": 1, "uncertainty": 1, "concurrency_external_effects": 1
        }
        score, level = calculate_risk_score(factors)
        self.assertLess(score, 3.60)
        self.assertEqual(level, "CRITICAL")

    def test_baseline_requires_all_nine_planning_gates_to_pass(self):
        plan = load_plan()
        plan["planning_readiness_gates"][8]["status"] = "NOT_RUN"
        errors, _ = PlanValidator(plan, require_baseline=True).validate()
        self.assertTrue(any("PG8 is not PASS" in error for error in errors))

    def test_done_task_requires_task_and_criterion_specific_evidence(self):
        plan = load_plan()
        task = plan["work_packages"][0]
        task["status"] = "DONE"
        task["verified_acceptance_criterion_ids"] = ["AC-001"]
        task["completion_evidence_refs"] = ["E-PG0"]
        errors, _ = PlanValidator(plan, require_baseline=True).validate()
        self.assertTrue(any("not linked to task P1-01" in error for error in errors))
        self.assertTrue(any("has no referenced CURRENT/PASS evidence for acceptance criterion AC-001" in error for error in errors))

    def test_verified_requirement_requires_evidence_for_every_acceptance_criterion(self):
        plan = load_plan()
        requirement = plan["requirements"][0]
        requirement["status"] = "VERIFIED"
        requirement["acceptance_criterion_ids"].append("AC-002")
        task = plan["work_packages"][0]
        second_criterion = copy.deepcopy(task["acceptance_criteria"][0])
        second_criterion["criterion_id"] = "AC-002"
        second_criterion["statement"] = "The second acceptance outcome is independently verified."
        task["acceptance_criteria"].append(second_criterion)
        evidence = copy.deepcopy(plan["evidence_registry"][0])
        evidence.update({
            "evidence_id": "E-AC-001",
            "locator": "evidence/PG0.md",
            "requirement_ids": ["REQ-001"],
            "acceptance_criterion_ids": ["AC-001"],
            "work_package_ids": ["P1-01"],
            "planning_gate_ids": []
        })
        plan["evidence_registry"].append(evidence)
        errors, _ = PlanValidator(plan).validate()
        self.assertTrue(any("VERIFIED requirement REQ-001 has no CURRENT/PASS local evidence for acceptance criterion AC-002" in error for error in errors))

    def test_hard_escalation_trigger_forces_critical_level(self):
        factors = {
            "impact": 1, "reversibility": 1, "data_sensitivity": 1,
            "scope": 1, "uncertainty": 1, "concurrency_external_effects": 1
        }
        score, level = calculate_risk_score(factors, ["real_financial_posting_or_movement"])
        self.assertEqual(score, 1.0)
        self.assertEqual(level, "CRITICAL")

    def test_legacy_schema_cannot_qualify_baseline(self):
        plan = load_plan()
        plan["schema_version"] = "1.0.0"
        plan["tasks"] = plan.pop("work_packages")
        plan.pop("planning_readiness_gates", None)
        plan.pop("evidence_registry", None)
        errors, _ = PlanValidator(plan, require_baseline=True).validate()
        self.assertTrue(any("legacy schema 1.0.0 cannot qualify a baseline" in error for error in errors))

    def test_evidence_path_traversal_is_rejected(self):
        plan = load_plan()
        plan["evidence_registry"][0]["locator"] = "../README.md"
        validator = PlanValidator(plan, require_baseline=True)
        validator.validate()
        validator.validate_evidence_files(validator.validate_evidence_registry(), FIXTURE.parent)
        self.assertTrue(any("portable relative path" in error for error in validator.errors))

    def test_evidence_symlink_escape_is_rejected(self):
        import tempfile
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            evidence_dir = root / "evidence"
            evidence_dir.mkdir()
            outside = root / "outside.md"
            outside.write_text("synthetic evidence", encoding="utf-8")
            link = evidence_dir / "escape.md"
            link.symlink_to(outside)
            plan = load_plan()
            plan["evidence_registry"][0]["locator"] = "escape.md"
            validator = PlanValidator(plan, require_baseline=True)
            validator.validate()
            validator.validate_evidence_files(validator.validate_evidence_registry(), evidence_dir)
            self.assertTrue(any("escapes evidence root" in error for error in validator.errors))

    def test_risk_record_hard_trigger_forces_critical_even_with_low_average(self):
        plan = load_plan()
        plan["risks"] = [{
            "risk_id": "RISK-001", "description": "Financial posting operation", "category": "DATA",
            "assessment_status": "ASSESSED",
            "factors": {"impact": 1, "reversibility": 1, "data_sensitivity": 1, "scope": 1, "uncertainty": 1, "concurrency_external_effects": 1},
            "weighted_score": 1.0, "level": "LOW",
            "hard_escalation_triggers": ["real_financial_posting_or_movement"],
            "mitigations": ["Controlled execution"], "owner": "Risk owner",
            "reviewed_at": "2026-12-18T00:00:00Z", "limitations": []
        }]
        errors, _ = PlanValidator(plan).validate()
        self.assertTrue(any("cannot be lower than calculated level CRITICAL" in error for error in errors))

    def test_assessed_plan_risk_requires_named_owner_and_review_timestamp(self):
        plan = load_plan()
        plan["risks"] = [{
            "risk_id": "RISK-001", "description": "Reviewed operational risk", "category": "OPERATIONAL",
            "assessment_status": "ASSESSED",
            "factors": {"impact": 2, "reversibility": 2, "data_sensitivity": 2, "scope": 2, "uncertainty": 2, "concurrency_external_effects": 2},
            "weighted_score": 2.0, "level": "MEDIUM", "hard_escalation_triggers": [],
            "mitigations": ["Scoped validation"], "owner": "Risk owner",
            "reviewed_at": "2026-12-18T00:00:00Z", "limitations": []
        }]
        plan["risks"][0]["owner"] = ""
        errors = validate_manifest_schema(plan, Path(__file__).resolve().parents[1])
        self.assertTrue(any("owner" in error for error in errors))
        plan["risks"][0]["owner"] = "Risk owner"
        plan["risks"][0]["reviewed_at"] = None
        errors = validate_manifest_schema(plan, Path(__file__).resolve().parents[1])
        self.assertTrue(any("reviewed_at" in error for error in errors))

    def test_calibrated_risk_record_rejects_forged_score(self):
        plan = load_plan()
        plan["risks"] = [{
            "risk_id": "RISK-001", "description": "High impact risk", "category": "DATA",
            "assessment_status": "ASSESSED",
            "factors": {"impact": 5, "reversibility": 2, "data_sensitivity": 1, "scope": 1, "uncertainty": 1, "concurrency_external_effects": 1},
            "weighted_score": 1.1, "level": "LOW", "hard_escalation_triggers": [], "mitigations": ["Independent review"],
            "owner": "Risk owner", "reviewed_at": "2026-12-18T00:00:00Z", "limitations": []
        }]
        errors, _ = PlanValidator(plan).validate()
        self.assertTrue(any("weighted_score does not match" in error for error in errors))
        self.assertTrue(any("cannot be lower than calculated level CRITICAL" in error for error in errors))

    def test_rejects_compound_owner_role(self):
        plan = load_plan()
        plan["work_packages"][0]["owner_role"] = "independent-reviewer / quality-engineer"
        errors, _ = PlanValidator(plan).validate()
        self.assertTrue(any("must specify a single primary owner" in error for error in errors))

    def test_rejects_boilerplate_acceptance_criteria(self):
        plan = load_plan()
        plan["work_packages"][0]["acceptance_criteria"][0]["statement"] = "يُقبل التثبيت عندما يتحقق التالي: نص عام."
        errors, _ = PlanValidator(plan).validate()
        self.assertTrue(any("boilerplate template text" in error for error in errors))

    def test_parallel_wave_rejects_overlapping_owned_paths(self):
        plan = load_plan()
        req2 = copy.deepcopy(plan["requirements"][0])
        req2.update({"requirement_id": "REQ-002", "work_package_ids": ["P1-02"], "acceptance_criterion_ids": ["AC-002"]})
        plan["requirements"].append(req2)
        t2 = copy.deepcopy(plan["work_packages"][0])
        t2.update({
            "work_package_id": "P1-02", "requirement_ids": ["REQ-002"], "owned_paths": ["src/demo/sub/"],
            "parallel_classification": "PARALLEL_CANDIDATE",
            "acceptance_criteria": [{
                "criterion_id": "AC-002", "statement": "Second task produces verified output.",
                "requirement_ids": ["REQ-002"], "verification_method": "Integration test",
                "expected_evidence": "Integration test log"
            }]
        })
        plan["work_packages"][0]["parallel_classification"] = "PARALLEL_CANDIDATE"
        plan["work_packages"].append(t2)
        plan["phases"][0]["work_package_ids"].append("P1-02")
        plan["phases"][0]["requirement_ids"].append("REQ-002")
        plan["schedule_waves"] = [{
            "wave_id": "WAVE-001", "work_package_ids": ["P1-01", "P1-02"], "execution_mode": "PARALLEL",
            "max_concurrency": 2, "integration_owner": "Lead",
            "parallel_assessment": {
                "status": "REVIEWED", "reviewer": "Lead", "checked_at": "2026-12-18T00:00:00Z",
                "reviewed_domains": ["paths", "modules", "contracts", "data", "configuration", "shared_resources", "integration"],
                "conflict_resolution": "Attempted parallel"
            }
        }]
        errors, _ = PlanValidator(plan).validate()
        self.assertTrue(any("overlapping owned_paths" in error for error in errors))

    def test_empty_evidence_file_and_sha256_mismatch_are_rejected(self):
        import hashlib, tempfile
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            ev = root / "proof.md"
            ev.write_text("   \n", encoding="utf-8")
            plan = load_plan()
            plan["evidence_registry"][0]["locator"] = "proof.md"
            validator = PlanValidator(plan, require_baseline=True)
            validator.validate()
            validator.validate_evidence_files(validator.validate_evidence_registry(), root)
            self.assertTrue(any("artifact is empty" in e for e in validator.errors))

            ev.write_text("real output", encoding="utf-8")
            plan["evidence_registry"][0]["sha256"] = hashlib.sha256(b"other").hexdigest()
            validator2 = PlanValidator(plan, require_baseline=True)
            validator2.validate()
            validator2.validate_evidence_files(validator2.validate_evidence_registry(), root)
            self.assertTrue(any("sha256 mismatch" in e for e in validator2.errors))

    def test_schemaless_empty_decision_object_is_rejected(self):
        plan = load_plan()
        plan["decisions"] = [{}]
        errors = validate_manifest_schema(plan, Path(__file__).resolve().parents[1])
        self.assertTrue(any("JSON Schema violation" in e for e in errors))

    def test_residual_risk_cannot_drop_without_completed_mitigation(self):
        plan = load_plan()
        plan["risks"] = [{
            "risk_id": "RISK-001", "description": "Data migration risk", "category": "DATA",
            "assessment_status": "ASSESSED",
            "factors": {"impact": 4, "reversibility": 3, "data_sensitivity": 3, "scope": 2, "uncertainty": 2, "concurrency_external_effects": 2},
            "weighted_score": 2.8, "level": "HIGH", "hard_escalation_triggers": [],
            "mitigations": ["Backup first"], "owner": "DBA", "reviewed_at": "2026-12-18T00:00:00Z", "limitations": [],
            "mitigation_actions": [{"action": "Verify backup", "owner": "DBA", "status": "PLANNED"}],
            "residual_assessment": {"weighted_score": 1.5, "level": "LOW"}
        }]
        errors, _ = PlanValidator(plan).validate()
        self.assertTrue(any("cannot lower residual_assessment" in e for e in errors))


if __name__ == "__main__":
    unittest.main()
