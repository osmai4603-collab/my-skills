from __future__ import annotations

import copy
import json
import unittest
from pathlib import Path

from validate_handoff import validate_handoff

FIXTURES = Path(__file__).parent / "fixtures"
HANDOFF = FIXTURES / "valid-handoff.json"
PLAN = FIXTURES / "valid-minimal-plan.json"
SCHEMA = Path(__file__).resolve().parents[1] / "templates" / "handoff-contract.schema.json"


def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


class HandoffValidatorTests(unittest.TestCase):
    def setUp(self):
        self.handoff = load_json(HANDOFF)
        self.plan = load_json(PLAN)

    def validate(self, handoff=None):
        return validate_handoff(
            handoff if handoff is not None else self.handoff,
            self.plan,
            FIXTURES,
            SCHEMA,
        )

    def test_valid_handoff_matches_plan_and_passes(self):
        errors, warnings = self.validate()
        self.assertEqual(errors, [])
        self.assertEqual(warnings, [])

    def test_plan_identity_mismatch_fails(self):
        handoff = copy.deepcopy(self.handoff)
        handoff["plan_id"] = "PLAN-OTHER"
        errors, _ = self.validate(handoff)
        self.assertTrue(any("plan_id does not match" in error for error in errors))

    def test_task_requirement_mapping_mismatch_fails(self):
        handoff = copy.deepcopy(self.handoff)
        handoff["requirement_ids"] = ["REQ-999"]
        errors, _ = self.validate(handoff)
        self.assertTrue(any("requirement_ids do not match" in error for error in errors))

    def test_missing_gate_fails(self):
        handoff = copy.deepcopy(self.handoff)
        handoff["gate_results"][-1] = copy.deepcopy(handoff["gate_results"][-2])
        errors, _ = self.validate(handoff)
        self.assertTrue(any("G0-G8 exactly once" in error for error in errors))

    def test_pass_gate_with_unknown_evidence_fails(self):
        handoff = copy.deepcopy(self.handoff)
        next(g for g in handoff["gate_results"] if g["gate_id"] == "G0")["evidence_refs"] = ["E-MISSING"]
        errors, _ = self.validate(handoff)
        self.assertTrue(any("references unknown evidence E-MISSING" in error for error in errors))

    def test_ready_for_review_rejects_unpassed_verification_gate(self):
        handoff = copy.deepcopy(self.handoff)
        next(g for g in handoff["gate_results"] if g["gate_id"] == "G5")["status"] = "NOT_RUN"
        errors, _ = self.validate(handoff)
        self.assertTrue(any("READY_FOR_REVIEW requires G5=PASS" in error for error in errors))

    def test_missing_artifact_fails(self):
        handoff = copy.deepcopy(self.handoff)
        handoff["evidence"][0]["artifact_ref"] = "handoff-evidence/no-such-file.md"
        errors, _ = self.validate(handoff)
        self.assertTrue(any("artifact does not exist" in error for error in errors))

    def test_hard_escalation_trigger_forces_critical_level(self):
        handoff = copy.deepcopy(self.handoff)
        handoff["risk"]["assessment_status"] = "ASSESSED"
        handoff["risk"]["factors"] = {
            "impact": 1, "reversibility": 1, "data_sensitivity": 1,
            "scope": 1, "uncertainty": 1, "concurrency_external_effects": 1
        }
        handoff["risk"]["hard_escalation_triggers"] = ["real_financial_posting_or_movement"]
        handoff["risk"]["score"] = 1.0
        handoff["risk"]["level"] = "LOW"
        errors, _ = self.validate(handoff)
        self.assertTrue(any("risk level cannot be lower than calculated level CRITICAL" in error for error in errors))

    def test_schema_invalid_handoff_returns_diagnostic_without_semantic_crash(self):
        handoff = copy.deepcopy(self.handoff)
        handoff["parallelism"] = []
        errors, _ = self.validate(handoff)
        self.assertTrue(any("JSON Schema violation" in error for error in errors))

    def _add_control_evidence(self, handoff, evidence_id, artifact_name, source):
        handoff["evidence"].append({
            "evidence_id": evidence_id,
            "acceptance_criterion_id": None,
            "requirement_ids": [],
            "type": "FILE",
            "source": source,
            "locator_type": "FILE",
            "artifact_ref": f"handoff-evidence/{artifact_name}",
            "created_at": "2026-12-18T01:00:00Z",
            "code_revision": None,
            "status": "CURRENT",
            "result": "PASS",
            "limitations": ["Synthetic test evidence only."]
        })

    def _mark_independent_review_passed(self, handoff):
        handoff["independent_review"] = {
            "required": True,
            "decision_basis": "An independent reviewer completed the required review.",
            "reviewer": "Independent reviewer",
            "result": "PASS",
            "findings": [],
            "evidence_refs": ["E-REVIEW"]
        }
        gate = next(g for g in handoff["gate_results"] if g["gate_id"] == "G6")
        gate.update({
            "status": "PASS",
            "action_or_command": "Review handoff evidence",
            "exit_code": 0,
            "evidence_refs": ["E-REVIEW"],
            "decision_basis": "Independent review completed and recorded."
        })
        self._add_control_evidence(handoff, "E-REVIEW", "review.md", "Independent review report")

    def test_high_risk_ready_handoff_passes_with_complete_review_and_recovery_evidence(self):
        handoff = copy.deepcopy(self.handoff)
        handoff["risk"] = {
            "assessment_status": "ASSESSED", "score": 2.8, "level": "HIGH",
            "factors": {"impact": 4, "reversibility": 4, "data_sensitivity": 2, "scope": 2, "uncertainty": 2, "concurrency_external_effects": 2},
            "hard_escalation_triggers": [], "mitigations": ["Controlled execution"],
            "owner": "Risk owner", "reviewed_at": "2026-12-18T00:00:00Z", "limitations": []
        }
        self._mark_independent_review_passed(handoff)
        self._add_control_evidence(handoff, "E-RECOVERY", "recovery.md", "Recovery plan")
        handoff["risk_controls"].update({
            "recovery_approach": "Restore from verified backup and replay the controlled change set.",
            "recovery_owner": "Recovery owner",
            "recovery_plan_evidence_ref": "E-RECOVERY"
        })
        errors, warnings = self.validate(handoff)
        self.assertEqual(errors, [])
        self.assertEqual(warnings, [])

    def test_critical_ready_handoff_passes_with_scoped_authorization_and_all_controls(self):
        handoff = copy.deepcopy(self.handoff)
        handoff["risk"] = {
            "assessment_status": "ASSESSED", "score": 1.0, "level": "CRITICAL",
            "factors": {"impact": 1, "reversibility": 1, "data_sensitivity": 1, "scope": 1, "uncertainty": 1, "concurrency_external_effects": 1},
            "hard_escalation_triggers": ["real_financial_posting_or_movement"],
            "mitigations": ["Approved, controlled financial operation"],
            "owner": "Financial risk owner", "reviewed_at": "2026-12-18T00:00:00Z", "limitations": []
        }
        self._mark_independent_review_passed(handoff)
        self._add_control_evidence(handoff, "E-RECOVERY", "recovery.md", "Verified recovery plan")
        self._add_control_evidence(handoff, "E-AUTH", "authorization.md", "Scoped approval record")
        handoff["risk_controls"].update({
            "recovery_approach": "Restore from the verified recovery point and reconcile posted results.",
            "recovery_owner": "Recovery owner",
            "recovery_plan_evidence_ref": "E-RECOVERY",
            "recovery_plan_verified": True,
            "execution_window": "Approved controlled window 2026-12-26T01:00:00Z to 2026-12-26T02:00:00Z",
            "stop_criteria": ["Any balance mismatch", "Any duplicate posting", "Any integrity check failure"],
            "post_action_verification": "Reconcile journal totals and independently confirm all balances.",
            "authorization": {
                "required": True,
                "authorized_by": "Authorized approver",
                "authorized_at": "2026-12-18T00:30:00Z",
                "approval_reference": "APPROVAL-SYNTHETIC-001",
                "approved_scope": "Single explicitly identified test operation only",
                "authorization_evidence_ref": "E-AUTH"
            }
        })
        errors, warnings = self.validate(handoff)
        self.assertEqual(errors, [])
        self.assertEqual(warnings, [])

    def test_high_risk_ready_handoff_requires_independent_review_and_recovery_evidence(self):
        handoff = copy.deepcopy(self.handoff)
        handoff["risk"] = {
            "assessment_status": "ASSESSED",
            "score": 2.8,
            "level": "HIGH",
            "factors": {
                "impact": 4, "reversibility": 4, "data_sensitivity": 2,
                "scope": 2, "uncertainty": 2, "concurrency_external_effects": 2
            },
            "hard_escalation_triggers": [],
            "mitigations": ["Controlled implementation and verification"],
            "owner": "Risk owner", "reviewed_at": "2026-12-18T00:00:00Z", "limitations": []
        }
        errors, _ = self.validate(handoff)
        self.assertTrue(any("HIGH risk requires independent_review.required=true" in error for error in errors))
        self.assertTrue(any("HIGH risk requires a named risk_controls.recovery_owner" in error for error in errors))
        self.assertTrue(any("HIGH risk requires recovery_plan_evidence_ref" in error for error in errors))

    def test_high_risk_cannot_mark_independent_review_gate_not_applicable(self):
        handoff = copy.deepcopy(self.handoff)
        handoff["risk"] = {
            "assessment_status": "ASSESSED", "score": 2.8, "level": "HIGH",
            "factors": {"impact": 4, "reversibility": 4, "data_sensitivity": 2, "scope": 2, "uncertainty": 2, "concurrency_external_effects": 2},
            "hard_escalation_triggers": [], "mitigations": ["Controlled verification"], "owner": "Risk owner", "reviewed_at": "2026-12-18T00:00:00Z", "limitations": []
        }
        errors, _ = self.validate(handoff)
        self.assertTrue(any("HIGH risk requires G6=PASS" in error for error in errors))

    def test_high_risk_requires_independent_review_evidence_reference(self):
        handoff = copy.deepcopy(self.handoff)
        handoff["risk"] = {
            "assessment_status": "ASSESSED", "score": 2.8, "level": "HIGH",
            "factors": {"impact": 4, "reversibility": 4, "data_sensitivity": 2, "scope": 2, "uncertainty": 2, "concurrency_external_effects": 2},
            "hard_escalation_triggers": [], "mitigations": ["Controlled verification"], "owner": "Risk owner", "reviewed_at": "2026-12-18T00:00:00Z", "limitations": []
        }
        handoff["independent_review"] = {
            "required": True, "decision_basis": "High-risk review is mandatory.",
            "reviewer": "Independent reviewer", "result": "PASS", "findings": [], "evidence_refs": []
        }
        errors, _ = self.validate(handoff)
        self.assertTrue(any("required independent review must reference CURRENT/PASS FILE evidence" in error for error in errors))

    def test_critical_ready_handoff_requires_scoped_authorization_and_stop_controls(self):
        handoff = copy.deepcopy(self.handoff)
        handoff["risk"] = {
            "assessment_status": "ASSESSED",
            "score": 1.0,
            "level": "CRITICAL",
            "factors": {
                "impact": 1, "reversibility": 1, "data_sensitivity": 1,
                "scope": 1, "uncertainty": 1, "concurrency_external_effects": 1
            },
            "hard_escalation_triggers": ["real_financial_posting_or_movement"],
            "mitigations": ["Controlled and authorized execution"],
            "owner": "Financial risk owner", "reviewed_at": "2026-12-18T00:00:00Z", "limitations": []
        }
        errors, _ = self.validate(handoff)
        self.assertTrue(any("CRITICAL risk requires a controlled execution_window" in error for error in errors))
        self.assertTrue(any("CRITICAL risk requires explicit stop_criteria" in error for error in errors))
        self.assertTrue(any("CRITICAL risk requires risk_controls.authorization.required=true" in error for error in errors))
        self.assertTrue(any("CRITICAL risk requires independent_review.required=true" in error for error in errors))

    def test_current_fail_evidence_must_still_resolve_to_an_existing_artifact(self):
        handoff = copy.deepcopy(self.handoff)
        handoff["evidence"][0]["result"] = "FAIL"
        handoff["evidence"][0]["artifact_ref"] = "handoff-evidence/missing-failed-run.md"
        errors, _ = self.validate(handoff)
        self.assertTrue(any("artifact does not exist" in error for error in errors))

    def test_assessed_handoff_risk_requires_named_owner_and_review_timestamp(self):
        for field, invalid in (("owner", ""), ("reviewed_at", None)):
            handoff = copy.deepcopy(self.handoff)
            handoff["risk"][field] = invalid
            errors, _ = self.validate(handoff)
            self.assertTrue(any("JSON Schema violation" in error and field in error for error in errors), field)

    def test_handoff_schema_rejects_windows_drive_and_backslash_artifact_paths(self):
        for locator in ("C:/private/handoff-proof.md", "handoff-evidence\\private.md"):
            handoff = copy.deepcopy(self.handoff)
            handoff["evidence"][0]["artifact_ref"] = locator
            errors, _ = self.validate(handoff)
            self.assertTrue(any("JSON Schema violation" in error for error in errors), locator)

    def test_windows_absolute_handoff_artifact_is_rejected(self):
        handoff = copy.deepcopy(self.handoff)
        handoff["evidence"][0]["artifact_ref"] = "C:/private/handoff-proof.md"
        errors, _ = self.validate(handoff)
        self.assertTrue(any("JSON Schema violation" in error for error in errors))

    def test_manual_upward_risk_escalation_requires_a_rationale(self):
        handoff = copy.deepcopy(self.handoff)
        handoff["risk"]["score"] = 1.0
        handoff["risk"]["level"] = "MEDIUM"
        handoff["risk"]["manual_escalation_rationale"] = None
        errors, _ = self.validate(handoff)
        self.assertTrue(any("manual_escalation_rationale is required" in error for error in errors))
        handoff["risk"]["manual_escalation_rationale"] = "Independent reviewer identified a conservative escalation basis."
        errors, _ = self.validate(handoff)
        self.assertFalse(any("manual_escalation_rationale is required" in error for error in errors))

    def test_parallel_execution_pass_requires_direct_current_evidence(self):
        handoff = copy.deepcopy(self.handoff)
        handoff["parallelism"]["actual_execution_gate"] = "PASS"
        handoff["parallelism"]["actual_execution_gate_basis"] = "Parallel execution was reviewed."
        handoff["parallelism"]["actual_execution_evidence_refs"] = ["E-MISSING"]
        errors, _ = self.validate(handoff)
        self.assertTrue(any("actual execution gate references unknown evidence E-MISSING" in error for error in errors))

    def test_ready_for_review_rejects_blockers(self):
        handoff = copy.deepcopy(self.handoff)
        handoff["blockers"] = ["Outstanding blocker"]
        errors, _ = self.validate(handoff)
        self.assertTrue(any("JSON Schema violation" in error for error in errors))

    def test_high_risk_rejects_self_review_by_executor(self):
        handoff = copy.deepcopy(self.handoff)
        handoff["risk"] = {
            "assessment_status": "ASSESSED", "score": 2.8, "level": "HIGH",
            "factors": {"impact": 4, "reversibility": 4, "data_sensitivity": 2, "scope": 2, "uncertainty": 2, "concurrency_external_effects": 2},
            "hard_escalation_triggers": [], "mitigations": ["Review"], "owner": "Risk owner", "reviewed_at": "2026-12-18T00:00:00Z", "limitations": []
        }
        handoff["gate_results"][6]["status"] = "PASS"
        handoff["gate_results"][6]["evidence_refs"] = ["E-G0"]
        handoff["independent_review"] = {
            "required": True, "decision_basis": "Mandatory",
            "reviewer": "Fixture Agent", "result": "PASS", "findings": [], "evidence_refs": ["E-G0"]
        }
        handoff["risk_controls"]["recovery_owner"] = "Ops"
        handoff["risk_controls"]["recovery_plan_evidence_ref"] = "E-G0"
        errors, _ = self.validate(handoff)
        self.assertTrue(any("cannot be the same as implementation executor" in e for e in errors))


if __name__ == "__main__":
    unittest.main()
