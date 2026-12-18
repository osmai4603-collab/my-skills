from __future__ import annotations

import copy
import json
import unittest
from pathlib import Path

from validate_plan import PlanValidator

FIXTURE = Path(__file__).parent / "fixtures" / "valid-minimal-plan.json"


def load_plan():
    return json.loads(FIXTURE.read_text(encoding="utf-8"))


def add_second_task(plan):
    req = plan["requirements"][0]
    req["task_ids"].append("P1-02")
    req["acceptance_criterion_ids"].append("AC-002")
    phase = plan["phases"][0]
    phase["task_ids"].append("P1-02")
    task = copy.deepcopy(plan["tasks"][0])
    task["task_id"] = "P1-02"
    task["title"] = "Verify demo capability"
    task["problem"] = "The delivered capability needs independent verification."
    task["objective"] = "Verify the capability against its acceptance criteria."
    task["depends_on"] = [{"task_id": "P1-01", "type": "TECHNICAL", "reason": "Verification needs the implementation", "completion_condition": "Implementation task is complete"}]
    task["acceptance_criteria"][0]["criterion_id"] = "AC-002"
    task["acceptance_criteria"][0]["statement"] = "The verification report records a pass."
    task["status"] = "NOT_STARTED"
    plan["tasks"].append(task)
    return task


class PlanValidatorTests(unittest.TestCase):
    def test_valid_baseline_plan_passes(self):
        errors, warnings = PlanValidator(load_plan(), require_baseline=True).validate()
        self.assertEqual(errors, [])
        self.assertEqual(warnings, [])

    def test_missing_requirement_mapping_fails(self):
        plan = load_plan()
        plan["requirements"][0]["task_ids"] = []
        errors, _ = PlanValidator(plan, require_baseline=True).validate()
        self.assertTrue(any("has no linked task" in error for error in errors))

    def test_unknown_dependency_fails(self):
        plan = load_plan()
        plan["tasks"][0]["depends_on"] = [{"task_id": "P9-99", "type": "TECHNICAL", "reason": "Unknown dependency fixture", "completion_condition": "Task complete"}]
        errors, _ = PlanValidator(plan, require_baseline=True).validate()
        self.assertTrue(any("depends on unknown task" in error for error in errors))

    def test_dependency_cycle_fails(self):
        plan = load_plan()
        add_second_task(plan)
        plan["tasks"][0]["depends_on"] = [{"task_id": "P1-02", "type": "TECHNICAL", "reason": "Cycle fixture", "completion_condition": "Task complete"}]
        plan["schedule_waves"] = [
            {"wave_id": "WAVE-001", "task_ids": ["P1-01"], "execution_mode": "SINGLE"},
            {"wave_id": "WAVE-002", "task_ids": ["P1-02"], "execution_mode": "SINGLE"}
        ]
        errors, _ = PlanValidator(plan, require_baseline=True).validate()
        self.assertTrue(any("contains a cycle" in error for error in errors))

    def test_wave_order_must_respect_dependency(self):
        plan = load_plan()
        add_second_task(plan)
        plan["schedule_waves"] = [
            {"wave_id": "WAVE-001", "task_ids": ["P1-02"], "execution_mode": "SINGLE"},
            {"wave_id": "WAVE-002", "task_ids": ["P1-01"], "execution_mode": "SINGLE"}
        ]
        errors, _ = PlanValidator(plan, require_baseline=True).validate()
        self.assertTrue(any("schedule order violation" in error for error in errors))

    def test_parallel_wave_requires_review(self):
        plan = load_plan()
        add_second_task(plan)
        plan["tasks"][0]["parallel_classification"] = "PARALLEL_CANDIDATE"
        plan["tasks"][1]["parallel_classification"] = "PARALLEL_CANDIDATE"
        plan["tasks"][1]["depends_on"] = []
        plan["schedule_waves"] = [
            {
                "wave_id": "WAVE-001",
                "task_ids": ["P1-01", "P1-02"],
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
        req["task_ids"] = []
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
            "wave_id": "WAVE-002", "task_ids": ["P1-01"], "execution_mode": "SINGLE"
        })
        errors, _ = PlanValidator(plan, require_baseline=True).validate()
        self.assertTrue(any("appears in more than one schedule wave" in error for error in errors))

    def test_well_reviewed_parallel_wave_passes_planning_checks(self):
        plan = load_plan()
        add_second_task(plan)
        plan["tasks"][0]["parallel_classification"] = "PARALLEL_CANDIDATE"
        plan["tasks"][1]["parallel_classification"] = "PARALLEL_CANDIDATE"
        plan["tasks"][1]["depends_on"] = []
        plan["schedule_waves"] = [{
            "wave_id": "WAVE-001",
            "task_ids": ["P1-01", "P1-02"],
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
        plan["tasks"][0]["parallel_classification"] = "PARALLEL_CANDIDATE"
        plan["tasks"][1]["parallel_classification"] = "PARALLEL_CONDITIONAL"
        plan["tasks"][1]["depends_on"] = []
        plan["schedule_waves"] = [{
            "wave_id": "WAVE-001",
            "task_ids": ["P1-01", "P1-02"],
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
        plan["tasks"][0]["status"] = "DONE"
        errors, _ = PlanValidator(plan, require_baseline=True).validate()
        self.assertTrue(any("must list every verified acceptance criterion" in error for error in errors))
        self.assertTrue(any("must include completion_evidence_refs" in error for error in errors))

    def test_unresolved_requirement_blocks_baseline(self):
        plan = load_plan()
        plan["requirements"][0]["scope"] = "UNRESOLVED"
        errors, _ = PlanValidator(plan, require_baseline=True).validate()
        self.assertTrue(any("remains UNRESOLVED" in error for error in errors))



if __name__ == "__main__":
    unittest.main()
