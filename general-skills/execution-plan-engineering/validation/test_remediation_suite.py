import copy
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

VALIDATION_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(VALIDATION_DIR))

from assess_plan_quality import assess_plan_quality
from lifecycle_control import (
    analyze_change_impact,
    compute_progress_and_variance,
    generate_post_execution_review,
    validate_lifecycle_transition,
)
from validate_bundle import ROOT, check_bundle
from validate_contracts import validate_contract
from validate_plan import PlanValidator
from validate_reproducibility import compare_qualification_results


def _load_valid_plan() -> dict:
    return json.loads((VALIDATION_DIR / "fixtures/valid-minimal-plan.json").read_text(encoding="utf-8"))


class RemediationSuiteTests(unittest.TestCase):
    def test_fix001_boilerplate_detection_rejects_three_identical_tasks(self):
        plan = _load_valid_plan()
        base_wp = copy.deepcopy(plan["work_packages"][0])
        for idx, tid in enumerate(["P1-02", "P1-03", "P1-04"], start=2):
            wp = copy.deepcopy(base_wp)
            wp["work_package_id"] = tid
            wp["owned_paths"] = [f"src/mod{idx}/"]
            wp["acceptance_criteria"][0]["criterion_id"] = f"AC-00{idx}"
            wp["acceptance_criteria"][0]["verification_method"] = "Run standard pytest suite"
            wp["acceptance_criteria"][0]["expected_evidence"] = "Standard pytest output"
            plan["work_packages"].append(wp)
            plan["phases"][0]["work_package_ids"].append(tid)
            plan["schedule_waves"].append({
                "wave_id": f"WAVE-00{idx}",
                "work_package_ids": [tid],
                "execution_mode": "SINGLE",
                "max_concurrency": 1,
                "parallel_assessment": None,
                "integration_owner": "Plan owner",
            })
        errors, _ = PlanValidator(plan).validate()
        self.assertTrue(any("boilerplate" in e.lower() for e in errors), errors)

    @unittest.skipUnless(
        (ROOT / "PACKAGE-MANIFEST.json").is_file(),
        "Suite-level release qualification report test requires the parent suite layout.",
    )
    def test_fix002_bundle_rejects_unit_test_count_mismatch(self):
        with tempfile.TemporaryDirectory() as tmp:
            clone = Path(tmp) / "bundle"
            shutil.copytree(ROOT, clone)
            report_path = clone / "RELEASE-QUALIFICATION-REPORT.md"
            text = report_path.read_text(encoding="utf-8")
            import re
            tampered = re.sub(r"Automated unit qualification:\s*PASS\s*\(\d+/\d+\)", "Automated unit qualification: PASS (1/1)", text)
            report_path.write_text(tampered, encoding="utf-8")
            errors = check_bundle(clone)
            self.assertTrue(any("unit test count" in e for e in errors), errors)

    def test_fix003_reproducibility_detects_tampered_scenario_status(self):
        recorded = {"counts": {"PASS": 70, "FAIL": 0}, "scenarios": [{"test_id": "PE-18", "status": "PASS"}]}
        reproduced = {"counts": {"PASS": 69, "FAIL": 1}, "scenarios": [{"test_id": "PE-18", "status": "FAIL"}]}
        mismatches = compare_qualification_results(recorded, reproduced)
        self.assertTrue(any("PE-18" in m for m in mismatches), mismatches)

    def test_fix004_evidence_sufficiency_enforces_type_and_zero_failures(self):
        vrec = {
            "schema_version": "2.0.0",
            "record_id": "VREC-002",
            "plan_id": "PLAN-TEST",
            "plan_version": "1.0.0",
            "work_package_id": "P1-01",
            "work_package_revision": 1,
            "execution_record_ref": "EREC-002",
            "verification_contract_ref": "VER-002",
            "verifier": "Reviewer-B",
            "executor": "Executor-A",
            "verified_at": "2026-12-31T00:00:00Z",
            "criterion_results": [{
                "criterion_id": "AC-001",
                "verdict": "PASS",
                "evidence_refs": ["E-001"],
                "evidence_sufficiency": {
                    "required_testability": "AUTOMATED_TEST",
                    "evidence_type": "MANUAL_REVIEW_NOTE",
                    "observed_result": "Looks good",
                    "failed_assertions": 1,
                    "skipped_assertions": 2,
                    "uncovered_gaps": ["edge case null input"],
                },
            }],
            "overall_verdict": "PASS",
        }
        errs = validate_contract("verification-record", vrec)
        self.assertTrue(any("insufficient" in e for e in errs), errs)
        self.assertTrue(any("failed_assertions" in e for e in errs), errs)
        self.assertTrue(any("skipped_assertions" in e for e in errs), errs)
        self.assertTrue(any("uncovered_gaps" in e for e in errs), errs)

    def test_fix005_source_section_coverage_validation(self):
        plan = _load_valid_plan()
        plan["sources"][0]["section_coverage"] = [
            {"section_id": "sec-1", "disposition": "MAPPED", "requirement_ids": []},
            {"section_id": "sec-2", "disposition": "OUT_OF_SCOPE", "rationale": ""},
        ]
        errors, _ = PlanValidator(plan).validate()
        self.assertTrue(any("lists no requirement_ids" in e for e in errors), errors)
        self.assertTrue(any("requires a rationale" in e for e in errors), errors)

    def test_fix006_overlapping_gaps_and_blocking_gap_coverage(self):
        plan = _load_valid_plan()
        plan["gaps"] = [
            {"gap_id": "GAP-001", "severity": "BLOCKING", "status": "OPEN", "overlapping_gaps": ["GAP-002"], "resolution_work_packages": []},
            {"gap_id": "GAP-002", "severity": "MEDIUM", "status": "ADDRESSED", "overlapping_gaps": [], "resolution_work_packages": ["P1-01"]},
        ]
        errors, _ = PlanValidator(plan).validate()
        self.assertTrue(any("resolution_work_packages" in e for e in errors), errors)
        self.assertTrue(any("not symmetric" in e for e in errors), errors)

    def test_fix007_resource_capacity_over_allocation(self):
        plan = _load_valid_plan()
        plan["resource_capacity"] = {"Backend-Dev": {"max_concurrent_tasks": 1}}
        plan["work_packages"][0]["owner"] = "Backend-Dev"
        wp2 = copy.deepcopy(plan["work_packages"][0])
        wp2["work_package_id"] = "P1-02"
        wp2["parallel_classification"] = "PARALLEL_CANDIDATE"
        wp2["owned_paths"] = ["src/other/"]
        wp2["acceptance_criteria"][0]["criterion_id"] = "AC-002"
        wp2["acceptance_criteria"][0]["verification_method"] = "Unit test P1-02"
        wp2["acceptance_criteria"][0]["expected_evidence"] = "Report P1-02"
        plan["work_packages"][0]["parallel_classification"] = "PARALLEL_CANDIDATE"
        plan["work_packages"].append(wp2)
        plan["phases"][0]["work_package_ids"].append("P1-02")
        plan["schedule_waves"] = [{
            "wave_id": "WAVE-001",
            "work_package_ids": ["P1-01", "P1-02"],
            "execution_mode": "PARALLEL",
            "max_concurrency": 2,
            "parallel_assessment": {
                "status": "REVIEWED",
                "reviewer": "Planner",
                "checked_at": "2026-12-31T00:00:00Z",
                "reviewed_domains": ["paths", "modules", "contracts", "data", "configuration", "shared_resources", "integration"],
                "conflict_resolution": "Distinct paths.",
            },
            "integration_owner": "Lead",
        }]
        errors, _ = PlanValidator(plan).validate()
        self.assertTrue(any("over-allocates Backend-Dev" in e for e in errors), errors)
        quality = assess_plan_quality(plan)
        self.assertTrue(quality["metrics"]["capacity_checks"]["has_over_allocation"])

    def test_fix008_009_010_013_015_lifecycle_impact_variance_and_review(self):
        plan = _load_valid_plan()
        # FIX-010: cannot skip stages
        errs = validate_lifecycle_transition("PLAN_INITIATION", "EXECUTION_MANAGEMENT", plan)
        self.assertTrue(any("cannot skip" in e for e in errs), errs)

        # FIX-009: change impact marks linked evidence STALE
        plan["evidence_registry"][0]["work_package_ids"] = ["P1-01"]
        impact = analyze_change_impact(plan, changed_req_ids=["REQ-001"], apply_stale=True)
        self.assertIn("P1-01", impact["impacted_work_packages"])
        self.assertTrue(impact["replanning_required"])
        self.assertEqual(plan["evidence_registry"][0]["freshness"], "STALE")

        # FIX-008 & FIX-015: variance & post-execution review
        plan["work_packages"][0]["actual_duration"] = 5.0
        plan["work_packages"][0]["actual_effort"] = 6.0
        baseline = {"in_scope_requirement_ids": ["REQ-001"], "planned_effort_hours": 4.0, "planned_duration": 3.0}
        var = compute_progress_and_variance(plan, baseline)
        self.assertEqual(var["effort"]["variance"], 2.0)
        self.assertEqual(var["schedule"]["variance"], 2.0)
        review = generate_post_execution_review(plan, baseline, ["Calibrate DB migration estimates."])
        self.assertEqual(review["lifecycle_stage"], "POST_EXECUTION_REVIEW")
        self.assertEqual(review["variance_summary"]["effort"]["variance"], 2.0)

        # FIX-013: quality score
        q = assess_plan_quality(plan)
        self.assertIn("overall_quality_score", q["metrics"])

    def test_fix014_contract_lifecycle_and_revision_checks(self):
        wp = {
            "schema_version": "1.0.0", "work_package_id": "P1-01", "contract_revision": 1,
            "contract_lifecycle_state": "SUPERSEDED",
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
                    "pass_condition": "Status is 200 and sub is non-empty",
                },
            }],
        }
        errs = validate_contract("work-package", wp, expected_contract_revision=2)
        self.assertTrue(any("SUPERSEDED" in e for e in errs), errs)
        self.assertTrue(any("stale or mismatched contract_revision" in e for e in errs), errs)


if __name__ == "__main__":
    unittest.main()
