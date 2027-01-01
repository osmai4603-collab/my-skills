#!/usr/bin/env python3
"""Validate an execution-safety handoff structurally and against its execution plan."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path
from typing import Any

try:
    from jsonschema import Draft202012Validator, FormatChecker
except ImportError:  # pragma: no cover
    Draft202012Validator = None  # type: ignore[assignment]
    FormatChecker = None  # type: ignore[assignment]

from validate_plan import PlanValidator, RISK_LEVEL_ORDER, validate_manifest_schema

GATE_IDS = {f"G{i}" for i in range(9)}
READY_REQUIRED_GATES = {"G0", "G1", "G2", "G3", "G4", "G5", "G7", "G8"}


def _load(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def _safe_artifact(locator: str, evidence_root: Path) -> tuple[bool, str]:
    candidate = Path(locator)
    if (candidate.is_absolute() or ".." in locator.split("/") or "\\" in locator
            or re.match(r"^[A-Za-z]:", locator) or locator.startswith("//")):
        return False, "artifact_ref must be a portable relative path using '/' and without '..'"
    root = evidence_root.resolve()
    try:
        resolved = (root / candidate).resolve(strict=True)
    except FileNotFoundError:
        return False, f"artifact does not exist: {locator}"
    except OSError as exc:
        return False, f"artifact cannot be inspected: {locator}: {exc}"
    if not resolved.is_relative_to(root):
        return False, f"artifact escapes evidence root: {locator}"
    if not resolved.is_file():
        return False, f"artifact is not a file: {locator}"
    return True, ""


def validate_handoff(
    handoff: dict[str, Any],
    plan: dict[str, Any],
    evidence_root: Path,
    schema_path: Path,
) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    if Draft202012Validator is None or FormatChecker is None:
        return ["jsonschema>=4.18,<5 is required; install execution-plan-engineering/requirements.txt"], []

    try:
        schema = _load(schema_path)
        Draft202012Validator.check_schema(schema)
        validator = Draft202012Validator(schema, format_checker=FormatChecker())
        for issue in sorted(validator.iter_errors(handoff), key=lambda item: (list(map(str, item.absolute_path)), item.message)):
            location = ".".join(str(part) for part in issue.absolute_path) or "$"
            errors.append(f"JSON Schema violation at {location}: {issue.message}")
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        return [f"cannot load/validate handoff JSON Schema: {exc}"], warnings

    if not isinstance(handoff, dict):
        return ["handoff root must be an object"], warnings
    if errors:
        # Semantic checks are intentionally skipped when the input violates its contract;
        # this avoids type errors and keeps diagnostics deterministic.
        return errors, warnings

    # Identity and scope alignment with the authoritative plan.
    if handoff.get("plan_id") != plan.get("plan_id"):
        errors.append("handoff plan_id does not match execution plan")
    if handoff.get("plan_version") != plan.get("plan_version"):
        errors.append("handoff plan_version does not match execution plan")

    tasks = {item.get("work_package_id"): item for item in plan.get("work_packages", []) if isinstance(item, dict)}
    task_id = handoff.get("work_package_id")
    task = tasks.get(task_id)
    if not task:
        errors.append(f"handoff work_package_id {task_id!r} does not exist in execution plan")
        return errors, warnings

    if handoff.get("phase_id") != task.get("phase_id"):
        errors.append("handoff phase_id does not match the task in execution plan")
    if set(handoff.get("requirement_ids", [])) != set(task.get("requirement_ids", [])):
        errors.append("handoff requirement_ids do not match the task in execution plan")
    plan_ac_ids = {ac.get("criterion_id") for ac in task.get("acceptance_criteria", []) if isinstance(ac, dict)}
    if set(handoff.get("acceptance_criterion_ids", [])) != plan_ac_ids:
        errors.append("handoff acceptance_criterion_ids do not match the task in execution plan")
    task_scope = task.get("scope", {})
    handoff_scope = handoff.get("scope", {})
    if set(handoff_scope.get("included", [])) != set(task_scope.get("included", [])) or set(handoff_scope.get("excluded", [])) != set(task_scope.get("excluded", [])):
        errors.append("handoff scope does not match the task scope in execution plan")

    task_waves = [wave.get("wave_id") for wave in plan.get("schedule_waves", []) if isinstance(wave, dict) and task_id in wave.get("work_package_ids", [])]
    if len(task_waves) > 1:
        errors.append("execution plan assigns the task to more than one wave")
    expected_wave = task_waves[0] if task_waves else None
    if handoff.get("wave_id") != expected_wave:
        errors.append(f"handoff wave_id does not match plan (expected {expected_wave!r})")

    # A claim that dependencies are satisfied must be grounded in predecessor task states.
    predecessor_ids = [dep.get("work_package_id") for dep in task.get("depends_on", []) if isinstance(dep, dict)]
    predecessor_states = {item.get("work_package_id"): item.get("status") for item in plan.get("work_packages", []) if isinstance(item, dict)}
    actual_dependencies_satisfied = all(predecessor_states.get(pid) in {"DONE", "CANCELLED"} for pid in predecessor_ids)
    if handoff.get("dependencies_satisfied") is True and not actual_dependencies_satisfied:
        errors.append("handoff claims dependencies_satisfied=true while one or more prerequisite tasks are not DONE/CANCELLED")
    if handoff.get("handoff_status") == "READY_FOR_REVIEW" and not actual_dependencies_satisfied:
        errors.append("READY_FOR_REVIEW handoff requires all prerequisite tasks to be DONE/CANCELLED")

    evidence_list = handoff.get("evidence", [])
    evidence_by_id: dict[str, dict[str, Any]] = {}
    for evidence in evidence_list if isinstance(evidence_list, list) else []:
        if not isinstance(evidence, dict):
            continue
        evidence_id = evidence.get("evidence_id")
        if evidence_id in evidence_by_id:
            errors.append(f"duplicate handoff evidence_id {evidence_id}")
        evidence_by_id[evidence_id] = evidence
        expected_locator = {"FILE": "FILE", "COMMAND_OUTPUT": "FILE", "TEST_REPORT": "FILE", "URL": "URL", "GIT_REF": "GIT_REF", "OTHER": "OTHER"}.get(evidence.get("type"))
        if expected_locator and evidence.get("locator_type") != expected_locator:
            errors.append(f"evidence {evidence_id} locator_type does not match its evidence type")
        if evidence.get("acceptance_criterion_id") not in (None, *plan_ac_ids):
            errors.append(f"evidence {evidence_id} references an acceptance criterion outside the task")
        if not set(evidence.get("requirement_ids", [] )).issubset(set(handoff.get("requirement_ids", []))):
            errors.append(f"evidence {evidence_id} references requirements outside the task")
        if evidence.get("acceptance_criterion_id"):
            expected_req_ids = next((set(ac.get("requirement_ids", [])) for ac in task.get("acceptance_criteria", []) if ac.get("criterion_id") == evidence.get("acceptance_criterion_id")), set())
            if set(evidence.get("requirement_ids", [])) != expected_req_ids:
                errors.append(f"evidence {evidence_id} requirement_ids do not match its acceptance criterion mapping")
        if evidence.get("status") == "CURRENT":
            if evidence.get("type") in {"COMMAND_OUTPUT", "TEST_REPORT"} and not evidence.get("code_revision"):
                errors.append(f"CURRENT evidence {evidence_id} of type {evidence.get('type')} requires code_revision")
            if not evidence.get("created_at"):
                errors.append(f"CURRENT evidence {evidence_id} requires created_at")
            if evidence.get("locator_type") == "FILE":
                artifact_ref = evidence.get("artifact_ref")
                if not isinstance(artifact_ref, str) or not artifact_ref:
                    errors.append(f"CURRENT evidence {evidence_id} requires artifact_ref")
                else:
                    ok, reason = _safe_artifact(artifact_ref, evidence_root)
                    if not ok:
                        errors.append(f"evidence {evidence_id}: {reason}")
                    elif evidence.get("result") == "PASS":
                        resolved_file = (evidence_root.resolve() / Path(artifact_ref)).resolve()
                        raw_bytes = resolved_file.read_bytes()
                        if len(raw_bytes) == 0 or not raw_bytes.decode("utf-8", errors="ignore").strip():
                            errors.append(f"evidence {evidence_id}: CURRENT/PASS artifact cannot be empty: {artifact_ref}")
                        declared_sha = evidence.get("sha256")
                        if isinstance(declared_sha, str) and declared_sha:
                            actual_sha = hashlib.sha256(raw_bytes).hexdigest()
                            if actual_sha != declared_sha:
                                errors.append(f"evidence {evidence_id}: sha256 mismatch (expected {declared_sha}, got {actual_sha})")
                    for covered in evidence.get("covered_files", []):
                        if not isinstance(covered, dict):
                            continue
                        cpath, csha = covered.get("path", ""), covered.get("sha256", "")
                        if cpath and csha:
                            ccand = Path(cpath)
                            if ccand.is_absolute() or ".." in cpath.split("/") or "\\" in cpath:
                                errors.append(f"evidence {evidence_id}: covered_files path must be relative: {cpath}")
                            else:
                                try:
                                    cresolved = (evidence_root.resolve() / ccand).resolve(strict=True)
                                    if cresolved.is_relative_to(evidence_root.resolve()) and cresolved.is_file():
                                        if hashlib.sha256(cresolved.read_bytes()).hexdigest() != csha:
                                            errors.append(f"evidence {evidence_id} is STALE: covered file {cpath} hash changed")
                                except OSError:
                                    errors.append(f"evidence {evidence_id} is STALE: covered file {cpath} is missing")
            elif evidence.get("acceptance_criterion_id") is not None:
                errors.append(f"acceptance evidence {evidence_id} must use a verifiable FILE artifact")

    # Actual parallel execution is a separate gate from planning classification.
    parallelism = handoff.get("parallelism", {})
    actual_gate = parallelism.get("actual_execution_gate")
    if actual_gate == "NOT_APPLICABLE" and len(parallelism.get("actual_execution_gate_basis", "")) < 10:
        errors.append("actual_execution_gate=NOT_APPLICABLE requires a meaningful actual_execution_gate_basis")
    if actual_gate == "PASS" and not parallelism.get("actual_execution_evidence_refs"):
        errors.append("actual_execution_gate=PASS requires actual_execution_evidence_refs")
    for evidence_id in parallelism.get("actual_execution_evidence_refs", []):
        ev = evidence_by_id.get(evidence_id)
        if not ev:
            errors.append(f"actual execution gate references unknown evidence {evidence_id}")
        elif ev.get("status") != "CURRENT" or ev.get("result") != "PASS" or ev.get("locator_type") != "FILE":
            errors.append(f"actual execution gate evidence {evidence_id} must be CURRENT/PASS FILE evidence")

    # Every gate is present exactly once; PASS must resolve to current passing evidence.
    gates = handoff.get("gate_results", [])
    gate_by_id: dict[str, dict[str, Any]] = {}
    for gate in gates if isinstance(gates, list) else []:
        if not isinstance(gate, dict):
            continue
        gate_id = gate.get("gate_id")
        if gate_id in gate_by_id:
            errors.append(f"duplicate execution gate {gate_id}")
        gate_by_id[gate_id] = gate
        refs = gate.get("evidence_refs", [])
        if gate.get("status") == "PASS":
            if not refs:
                errors.append(f"PASS execution gate {gate_id} must reference evidence")
            for evidence_id in refs:
                ev = evidence_by_id.get(evidence_id)
                if not ev:
                    errors.append(f"PASS execution gate {gate_id} references unknown evidence {evidence_id}")
                elif ev.get("status") != "CURRENT" or ev.get("result") != "PASS":
                    errors.append(f"PASS execution gate {gate_id} evidence {evidence_id} is not CURRENT/PASS")
                elif ev.get("locator_type") != "FILE":
                    errors.append(f"PASS execution gate {gate_id} evidence {evidence_id} must have a verifiable FILE artifact")
    if set(gate_by_id) != GATE_IDS:
        errors.append(f"handoff must contain G0-G8 exactly once; missing={sorted(GATE_IDS-set(gate_by_id))}, extra={sorted(set(gate_by_id)-GATE_IDS)}")

    if handoff.get("handoff_status") == "READY_FOR_REVIEW":
        for gate_id in sorted(READY_REQUIRED_GATES):
            if gate_by_id.get(gate_id, {}).get("status") != "PASS":
                errors.append(f"READY_FOR_REVIEW requires {gate_id}=PASS")
        if gate_by_id.get("G6", {}).get("status") not in {"PASS", "NOT_APPLICABLE"}:
            errors.append("READY_FOR_REVIEW requires G6=PASS or a justified NOT_APPLICABLE")
        if gate_by_id.get("G6", {}).get("status") == "NOT_APPLICABLE" and len(gate_by_id.get("G6", {}).get("decision_basis", "")) < 10:
            errors.append("G6 NOT_APPLICABLE requires a meaningful decision_basis")
        if handoff.get("implementation_status") != "IMPLEMENTED":
            errors.append("READY_FOR_REVIEW requires implementation_status=IMPLEMENTED")
        if handoff.get("risk", {}).get("assessment_status") != "ASSESSED":
            errors.append("READY_FOR_REVIEW requires an assessed risk record")
        for criterion_id in handoff.get("acceptance_criterion_ids", []):
            criterion_evidence = [ev for ev in evidence_by_id.values() if ev.get("acceptance_criterion_id") == criterion_id and ev.get("status") == "CURRENT" and ev.get("result") == "PASS" and ev.get("locator_type") == "FILE"]
            if not criterion_evidence:
                errors.append(f"READY_FOR_REVIEW lacks CURRENT/PASS FILE evidence for acceptance criterion {criterion_id}")
        if handoff.get("blockers"):
            errors.append("READY_FOR_REVIEW cannot contain blockers")
        if handoff.get("parallelism", {}).get("actual_execution_gate") not in {"PASS", "NOT_APPLICABLE"}:
            errors.append("READY_FOR_REVIEW requires actual_execution_gate=PASS or justified NOT_APPLICABLE")
        if handoff.get("parallelism", {}).get("concurrent_work_package_ids") and handoff.get("parallelism", {}).get("actual_execution_gate") != "PASS":
            errors.append("a handoff with concurrent_work_package_ids requires actual_execution_gate=PASS")
        review = handoff.get("independent_review", {})
        risk_level = handoff.get("risk", {}).get("level")
        if risk_level in {"HIGH", "CRITICAL"} and gate_by_id.get("G6", {}).get("status") != "PASS":
            errors.append(f"{risk_level} risk requires G6=PASS; NOT_APPLICABLE is not permitted")
        if risk_level in {"HIGH", "CRITICAL"} and not review.get("required"):
            errors.append(f"{risk_level} risk requires independent_review.required=true")
        if (review.get("required") or risk_level in {"HIGH", "CRITICAL"}) and review.get("result") != "PASS":
            errors.append("required independent review must PASS before READY_FOR_REVIEW")
        if (review.get("required") or risk_level in {"HIGH", "CRITICAL"}) and not review.get("reviewer"):
            errors.append("required independent review must name its reviewer")
        if (review.get("required") or risk_level in {"HIGH", "CRITICAL"}) and review.get("reviewer"):
            reviewer_norm = str(review.get("reviewer")).strip().lower()
            impl_executors = {
                str(gate_by_id.get(gid, {}).get("executor") or "").strip().lower()
                for gid in ("G4", "G5")
                if gate_by_id.get(gid, {}).get("executor")
            }
            if reviewer_norm in impl_executors:
                errors.append(f"independent review reviewer {review.get('reviewer')!r} cannot be the same as implementation executor")
        if review.get("required") or risk_level in {"HIGH", "CRITICAL"}:
            review_refs = review.get("evidence_refs", [])
            if not review_refs:
                errors.append("required independent review must reference CURRENT/PASS FILE evidence")
            for evidence_id in review_refs:
                review_evidence = evidence_by_id.get(evidence_id)
                if not review_evidence or review_evidence.get("status") != "CURRENT" or review_evidence.get("result") != "PASS" or review_evidence.get("locator_type") != "FILE":
                    errors.append(f"independent review evidence {evidence_id} must be CURRENT/PASS FILE evidence")

        controls = handoff.get("risk_controls", {})
        evidence_ref = controls.get("recovery_plan_evidence_ref")
        if risk_level in {"MEDIUM", "HIGH", "CRITICAL"} and not controls.get("recovery_approach", "").strip():
            errors.append(f"{risk_level} risk requires a documented recovery_approach")
        if risk_level in {"HIGH", "CRITICAL"}:
            if not controls.get("recovery_owner"):
                errors.append(f"{risk_level} risk requires a named risk_controls.recovery_owner")
            recovery_evidence = evidence_by_id.get(evidence_ref) if evidence_ref else None
            if not recovery_evidence or recovery_evidence.get("status") != "CURRENT" or recovery_evidence.get("result") != "PASS" or recovery_evidence.get("locator_type") != "FILE":
                errors.append(f"{risk_level} risk requires recovery_plan_evidence_ref to identify CURRENT/PASS FILE evidence")
        if risk_level == "CRITICAL":
            if controls.get("recovery_plan_verified") is not True:
                errors.append("CRITICAL risk requires recovery_plan_verified=true")
            if not controls.get("execution_window"):
                errors.append("CRITICAL risk requires a controlled execution_window")
            if not controls.get("stop_criteria"):
                errors.append("CRITICAL risk requires explicit stop_criteria")
            if not controls.get("post_action_verification"):
                errors.append("CRITICAL risk requires post_action_verification")
            authorization = controls.get("authorization", {})
            for field in ("authorized_by", "authorized_at", "approval_reference", "approved_scope", "authorization_evidence_ref"):
                if not authorization.get(field):
                    errors.append(f"CRITICAL risk requires authorization.{field}")
            authorization_evidence = evidence_by_id.get(authorization.get("authorization_evidence_ref")) if authorization.get("authorization_evidence_ref") else None
            if not authorization_evidence or authorization_evidence.get("status") != "CURRENT" or authorization_evidence.get("result") != "PASS" or authorization_evidence.get("locator_type") != "FILE":
                errors.append("CRITICAL risk requires authorization_evidence_ref to identify CURRENT/PASS FILE evidence")
            if authorization.get("required") is not True:
                errors.append("CRITICAL risk requires risk_controls.authorization.required=true")
        if not handoff.get("commit", {}).get("id") and not handoff.get("commit", {}).get("reason_if_unavailable"):
            errors.append("when no commit is available, reason_if_unavailable must be provided")

    if handoff.get("handoff_status") == "BLOCKED" and not handoff.get("blockers"):
        errors.append("BLOCKED handoff must list at least one blocker")

    # Verify risk score and level with the same calibrated model as the planning validator.
    risk = handoff.get("risk", {})
    if risk.get("assessment_status") == "ASSESSED":
        from validate_plan import calculate_risk_score
        try:
            expected_score, expected_level = calculate_risk_score(
                risk.get("factors", {}), risk.get("hard_escalation_triggers", [])
            )
            if risk.get("score") is None or abs(float(risk.get("score")) - expected_score) > 0.02:
                errors.append(f"handoff risk score must equal calibrated score {expected_score:.2f}")
            actual_level = risk.get("level")
            if actual_level not in RISK_LEVEL_ORDER or RISK_LEVEL_ORDER[actual_level] < RISK_LEVEL_ORDER[expected_level]:
                errors.append(f"handoff risk level cannot be lower than calculated level {expected_level}")
            elif RISK_LEVEL_ORDER[actual_level] > RISK_LEVEL_ORDER[expected_level] and not str(risk.get("manual_escalation_rationale") or "").strip():
                errors.append(f"handoff manual_escalation_rationale is required to raise level above {expected_level}")
        except (TypeError, ValueError) as exc:
            errors.append(f"handoff risk factors are invalid: {exc}")

    return errors, warnings


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("handoff", type=Path, help="path to handoff JSON")
    parser.add_argument("--plan", type=Path, required=True, help="authoritative execution-plan.json")
    parser.add_argument("--evidence-root", type=Path, help="root for relative evidence artifacts (default: current directory)")
    args = parser.parse_args()

    try:
        handoff = _load(args.handoff)
        plan = _load(args.plan)
    except FileNotFoundError as exc:
        print(f"ERROR: file not found: {exc.filename}", file=sys.stderr)
        return 2
    except json.JSONDecodeError as exc:
        print(f"ERROR: invalid JSON: {exc}", file=sys.stderr)
        return 2
    except OSError as exc:
        print(f"ERROR: cannot read input: {exc}", file=sys.stderr)
        return 2

    if not isinstance(handoff, dict) or not isinstance(plan, dict):
        print("ERROR: handoff and plan roots must be JSON objects", file=sys.stderr)
        return 2

    bundle_root = Path(__file__).resolve().parents[2]
    plan_schema_errors = validate_manifest_schema(plan, bundle_root)
    if plan_schema_errors:
        print("ERROR: authoritative plan violates its JSON Schema:")
        for error in plan_schema_errors:
            print(f"  - {error}")
        return 1
    plan_validator = PlanValidator(plan)
    plan_errors, _ = plan_validator.validate()
    plan_evidence_root = args.evidence_root or args.plan.parent
    if plan.get("schema_version") == "1.1.0":
        plan_validator.validate_evidence_files(plan_validator.validate_evidence_registry(), plan_evidence_root)
    if plan_errors:
        print("ERROR: authoritative plan is invalid:")
        for error in plan_errors:
            print(f"  - {error}")
        return 1

    errors, warnings = validate_handoff(
        handoff,
        plan,
        args.evidence_root or Path.cwd(),
        bundle_root / "execution-plan-engineering" / "templates" / "handoff-contract.schema.json",
    )
    for warning in warnings:
        print(f"WARNING: {warning}")
    for error in errors:
        print(f"ERROR: {error}")
    if errors:
        print(f"FAILED: {len(errors)} error(s), {len(warnings)} warning(s)")
        return 1
    print(f"PASS: handoff structure and plan alignment checks passed ({len(warnings)} warning(s))")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
