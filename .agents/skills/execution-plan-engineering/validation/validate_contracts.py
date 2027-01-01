#!/usr/bin/env python3
"""Validate separated WorkPackage, Execution, Verification, VerificationRecord, and ADR contracts."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

try:
    from jsonschema import Draft202012Validator, FormatChecker
except ImportError:
    Draft202012Validator = None  # type: ignore[assignment]
    FormatChecker = None  # type: ignore[assignment]

ROOT = Path(__file__).resolve().parents[2]
CONTRACTS_DIR = ROOT / "execution-plan-engineering" / "templates" / "contracts"

SCHEMA_MAP = {
    "work-package": CONTRACTS_DIR / "work-package.schema.json",
    "execution": CONTRACTS_DIR / "execution-contract.schema.json",
    "verification": CONTRACTS_DIR / "verification-contract.schema.json",
    "verification-record": CONTRACTS_DIR / "verification-record.schema.json",
    "execution-record": CONTRACTS_DIR / "execution-record.schema.json",
    "adr": CONTRACTS_DIR / "adr.schema.json",
}


def validate_contract(
    kind: str,
    data: dict[str, Any],
    root: Path = ROOT,
    expected_contract_revision: int | None = None,
) -> list[str]:
    if Draft202012Validator is None or FormatChecker is None:
        return ["jsonschema>=4.18,<5 is required"]
    schema_path = (root / "execution-plan-engineering" / "templates" / "contracts" / SCHEMA_MAP[kind].name)
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    errors = [
        f"JSON Schema violation at {'.'.join(str(p) for p in issue.absolute_path) or '$'}: {issue.message}"
        for issue in sorted(validator.iter_errors(data), key=lambda i: (list(map(str, i.absolute_path)), i.message))
    ]
    if errors:
        return errors

    if kind == "work-package":
        ids = [x.get("criterion_id") for x in data.get("acceptance_criteria", []) if isinstance(x, dict)]
        if len(ids) != len(set(ids)):
            errors.append("WorkPackage contains duplicate acceptance criterion IDs")
        requirement_ids = set(data.get("requirement_ids", []))
        for ac in data.get("acceptance_criteria", []):
            if isinstance(ac, dict) and not set(ac.get("requirement_ids", [])) <= requirement_ids:
                errors.append(f"acceptance criterion {ac.get('criterion_id')} references requirements outside WorkPackage")
        if data.get("contract_lifecycle_state") == "SUPERSEDED":
            errors.append("cannot execute or hand off a SUPERSEDED work-package contract")
        if expected_contract_revision is not None and data.get("contract_revision") != expected_contract_revision:
            errors.append(
                f"stale or mismatched contract_revision: got {data.get('contract_revision')!r}, expected {expected_contract_revision!r}"
            )
        if data.get("work_purpose") == "ENABLER" and not str(data.get("enabler_rationale") or "").strip():
            errors.append("ENABLER WorkPackage requires a non-empty enabler_rationale")
        dur = data.get("duration_estimate")
        if isinstance(dur, dict) and not (dur["min"] <= dur["likely"] <= dur["max"]):
            errors.append("duration_estimate must satisfy min <= likely <= max")
    elif kind in {"execution", "verification"}:
        if kind == "verification":
            ids = [x.get("criterion_id") for x in data.get("criterion_coverage", []) if isinstance(x, dict)]
            if len(ids) != len(set(ids)):
                errors.append("Verification Contract contains duplicate criterion coverage")
        if kind == "execution":
            ids = [x.get("action_id") for x in data.get("allowed_actions", []) if isinstance(x, dict)]
            if len(ids) != len(set(ids)):
                errors.append("Execution Contract contains duplicate allowed action IDs")
        # Both downstream contracts bind to the exact WorkPackage revision.
        bound_revision = data.get("work_package_revision")
        if expected_contract_revision is not None and bound_revision != expected_contract_revision:
            errors.append(
                f"stale or mismatched work_package_revision: got {bound_revision!r}, expected {expected_contract_revision!r}"
            )
        allowed_ids = {a["action_id"] for a in data.get("allowed_actions", [])}
        prohibited = set(data.get("prohibited_actions", []))
        overlap = allowed_ids & prohibited
        if overlap:
            errors.append(f"allowed_actions and prohibited_actions overlap: {', '.join(sorted(overlap))}")
        for action in data.get("allowed_actions", []):
            if action.get("approval_required") and not action.get("approval_gate_id"):
                errors.append(f"allowed_action {action.get('action_id')} with approval_required=true must specify approval_gate_id")
    elif kind == "verification-record":
        verifier = str(data.get("verifier", "")).strip().lower()
        executor = str(data.get("executor", "")).strip().lower()
        if verifier == executor:
            errors.append("verification-record verifier cannot be identical to executor")
        allowed_evidence_by_testability = {
            "AUTOMATED_TEST": {"AUTOMATED_TEST_REPORT"},
            "CONTRACT_CHECK": {"CONTRACT_TEST_REPORT", "AUTOMATED_TEST_REPORT"},
            "BENCHMARK": {"BENCHMARK_REPORT"},
            "STATIC_INSPECTION": {"STATIC_ANALYSIS_REPORT", "AUTOMATED_TEST_REPORT"},
            "MANUAL_REVIEW": {"MANUAL_REVIEW_NOTE", "STATIC_ANALYSIS_REPORT", "AUTOMATED_TEST_REPORT", "CONTRACT_TEST_REPORT", "BENCHMARK_REPORT"},
        }
        for cr in data.get("criterion_results", []):
            suff = cr.get("evidence_sufficiency")
            if isinstance(suff, dict):
                req_t = suff.get("required_testability")
                ev_t = suff.get("evidence_type")
                if req_t in allowed_evidence_by_testability and ev_t not in allowed_evidence_by_testability[req_t]:
                    errors.append(
                        f"criterion {cr.get('criterion_id')}: evidence_type {ev_t!r} is insufficient for required_testability {req_t!r}"
                    )
                if cr.get("verdict") == "PASS":
                    if (suff.get("failed_assertions") or 0) > 0:
                        errors.append(f"criterion {cr.get('criterion_id')}: verdict=PASS contradicts failed_assertions={suff.get('failed_assertions')}")
                    if (suff.get("skipped_assertions") or 0) > 0:
                        errors.append(f"criterion {cr.get('criterion_id')}: verdict=PASS cannot accept skipped_assertions={suff.get('skipped_assertions')}")
                    if suff.get("uncovered_gaps"):
                        errors.append(f"criterion {cr.get('criterion_id')}: verdict=PASS cannot leave uncovered_gaps: {suff.get('uncovered_gaps')}")
        if data.get("overall_verdict") == "PASS":
            if any(cr.get("verdict") != "PASS" or not cr.get("evidence_refs") for cr in data.get("criterion_results", [])):
                errors.append("overall_verdict=PASS requires every criterion_result to be PASS with evidence_refs")
        result_ids = [cr.get("criterion_id") for cr in data.get("criterion_results", []) if isinstance(cr, dict)]
        if len(result_ids) != len(set(result_ids)):
            errors.append("verification-record contains duplicate criterion_results")
        if data.get("overall_verdict") == "PASS":
            for cr in data.get("criterion_results", []):
                suff = cr.get("evidence_sufficiency") or {}
                if not suff:
                    errors.append(f"criterion {cr.get('criterion_id')}: PASS requires evidence_sufficiency")
                if suff.get("uncovered_gaps") or (suff.get("failed_assertions") or 0) or (suff.get("skipped_assertions") or 0):
                    errors.append(f"criterion {cr.get('criterion_id')}: PASS requires zero failures/skips and no uncovered gaps")
    elif kind == "execution-record":
        if data.get("status") == "COMPLETED" and data.get("failure_events"):
            unresolved = [x.get("event_id") for x in data.get("failure_events", []) if isinstance(x, dict) and x.get("resolution_status") == "UNRESOLVED"]
            if unresolved:
                errors.append("COMPLETED execution record has unresolved failure events: " + ", ".join(unresolved))
    elif kind == "adr":
        option_ids = {o.get("option_id") for o in data.get("options", [])}
        if data.get("selected_option") not in option_ids:
            errors.append(f"selected_option {data.get('selected_option')!r} must match one of the defined options")
        if data.get("status") == "APPROVED" and not str(data.get("approved_by") or "").strip():
            errors.append("APPROVED ADR requires approved_by")

    return errors



def _duplicates(values: list[Any]) -> list[str]:
    seen: set[Any] = set()
    dup: set[str] = set()
    for value in values:
        if value in seen:
            dup.add(str(value))
        seen.add(value)
    return sorted(dup)


def validate_contract_set(
    work_package: dict[str, Any],
    execution: dict[str, Any],
    verification: dict[str, Any],
) -> list[str]:
    """Validate the three contracts as one versioned, internally consistent set."""
    errors: list[str] = []
    wp_id = work_package.get("work_package_id")
    wp_revision = work_package.get("contract_revision")
    plan_id = work_package.get("plan_id")
    plan_version = work_package.get("plan_version")

    for label, contract in (("execution", execution), ("verification", verification)):
        for field, expected in (("work_package_id", wp_id), ("work_package_revision", wp_revision),
                                ("plan_id", plan_id), ("plan_version", plan_version)):
            if contract.get(field) != expected:
                errors.append(f"{label} contract {field} does not match WorkPackage ({expected!r})")

    acceptance = work_package.get("acceptance_criteria", [])
    acceptance_ids_list = [x.get("criterion_id") for x in acceptance if isinstance(x, dict)]
    duplicate_acceptance = _duplicates(acceptance_ids_list)
    if duplicate_acceptance:
        errors.append("WorkPackage contains duplicate acceptance criterion IDs: " + ", ".join(duplicate_acceptance))
    acceptance_ids = set(acceptance_ids_list)

    for ac in acceptance:
        if not isinstance(ac, dict):
            continue
        reqs = ac.get("requirement_ids", [])
        unknown_reqs = set(reqs) - set(work_package.get("requirement_ids", []))
        if unknown_reqs:
            errors.append(f"acceptance criterion {ac.get('criterion_id')} references unknown requirements: " + ", ".join(sorted(unknown_reqs)))

    coverage = verification.get("criterion_coverage", [])
    coverage_ids_list = [x.get("criterion_id") for x in coverage if isinstance(x, dict)]
    duplicate_coverage = _duplicates(coverage_ids_list)
    if duplicate_coverage:
        errors.append("Verification Contract contains duplicate criterion coverage: " + ", ".join(duplicate_coverage))
    covered_ids = set(coverage_ids_list)
    missing = acceptance_ids - covered_ids
    unknown = covered_ids - acceptance_ids
    if missing:
        errors.append("Verification Contract missing acceptance criteria: " + ", ".join(sorted(missing)))
    if unknown:
        errors.append("Verification Contract references unknown acceptance criteria: " + ", ".join(sorted(unknown)))

    action_ids = [x.get("action_id") for x in execution.get("allowed_actions", []) if isinstance(x, dict)]
    duplicate_actions = _duplicates(action_ids)
    if duplicate_actions:
        errors.append("Execution Contract contains duplicate allowed action IDs: " + ", ".join(duplicate_actions))
    allowed_ids = set(action_ids)
    prohibited = set(execution.get("prohibited_actions", []))
    if allowed_ids & prohibited:
        errors.append("Execution Contract allowed/prohibited action overlap: " + ", ".join(sorted(allowed_ids & prohibited)))

    if work_package.get("contract_lifecycle_state") == "SUPERSEDED":
        errors.append("cannot validate a contract set for a SUPERSEDED WorkPackage")
    return errors


def validate_execution_record(data: dict[str, Any], plan: dict[str, Any] | None = None) -> list[str]:
    """Validate execution record linkage and consistency with its WorkPackage/plan."""
    errors: list[str] = []
    required = ("record_id", "work_package_id", "execution_contract_ref", "executor", "started_at", "status", "changed_artifacts")
    for field in required:
        if data.get(field) in (None, ""):
            errors.append(f"execution record requires non-empty {field}")
    if data.get("status") == "COMPLETED" and not data.get("ended_at"):
        errors.append("COMPLETED execution record requires ended_at")
    if data.get("status") == "COMPLETED":
        unresolved = [x.get("event_id") for x in data.get("failure_events", []) if isinstance(x, dict) and x.get("resolution_status") == "UNRESOLVED"]
        if unresolved:
            errors.append("COMPLETED execution record cannot contain unresolved failure_events: " + ", ".join(unresolved))
    if plan is not None:
        matches = [wp for wp in plan.get("work_packages", []) if isinstance(wp, dict) and wp.get("work_package_id") == data.get("work_package_id")]
        if len(matches) != 1:
            errors.append("execution record must resolve to exactly one WorkPackage in plan")
        elif data.get("work_package_revision") != matches[0].get("contract_revision"):
            errors.append("execution record work_package_revision does not match current WorkPackage contract_revision")
        if data.get("plan_id") != plan.get("plan_id") or data.get("plan_version") != plan.get("plan_version"):
            errors.append("execution record plan identity/version does not match plan")
    return errors


def validate_verification_record(
    record: dict[str, Any],
    execution_record: dict[str, Any] | None = None,
    verification_contract: dict[str, Any] | None = None,
    evidence_root: Path | None = None,
) -> list[str]:
    """Bind a Verification Record to its execution, contract coverage and resolvable evidence."""
    errors: list[str] = []
    if execution_record is not None:
        if record.get("work_package_id") != execution_record.get("work_package_id"):
            errors.append("Verification Record work_package_id does not match Execution Record")
        if record.get("execution_record_ref") not in {execution_record.get("record_id"), f"{execution_record.get('record_id')}@1"}:
            errors.append("Verification Record execution_record_ref does not resolve to supplied Execution Record")
        if str(record.get("executor", "")).strip().casefold() != str(execution_record.get("executor", "")).strip().casefold():
            errors.append("Verification Record executor does not match Execution Record executor")
    if verification_contract is not None:
        if record.get("work_package_id") != verification_contract.get("work_package_id"):
            errors.append("Verification Record work_package_id does not match Verification Contract")
        if record.get("verification_contract_ref") not in {verification_contract.get("verification_contract_id"), f"{verification_contract.get('verification_contract_id')}@{verification_contract.get('contract_revision', 1)}"}:
            errors.append("Verification Record verification_contract_ref does not resolve to supplied Verification Contract")
        expected = {x.get("criterion_id") for x in verification_contract.get("criterion_coverage", []) if isinstance(x, dict)}
        actual_list = [x.get("criterion_id") for x in record.get("criterion_results", []) if isinstance(x, dict)]
        actual = set(actual_list)
        if len(actual_list) != len(actual):
            errors.append("Verification Record contains duplicate criterion_results")
        if actual != expected:
            errors.append("Verification Record criterion_results must exactly match Verification Contract coverage; "
                          f"missing={sorted(expected-actual)}, unknown={sorted(actual-expected)}")
    if record.get("completion_decision", {}).get("decision") == "ACCEPTED" and record.get("overall_verdict") != "PASS":
        errors.append("completion_decision=ACCEPTED requires overall_verdict=PASS")
    if evidence_root is not None:
        root = evidence_root.resolve()
        for result in record.get("criterion_results", []):
            if not isinstance(result, dict):
                continue
            for ref in result.get("evidence_refs", []):
                # Evidence references are repository-relative paths. Logical IDs may be used only
                # when no evidence_root is supplied; with a root, every reference must resolve.
                candidate = (root / str(ref)).resolve()
                try:
                    candidate.relative_to(root)
                except ValueError:
                    errors.append(f"evidence reference escapes evidence_root: {ref}")
                    continue
                if not candidate.is_file() or candidate.stat().st_size == 0:
                    errors.append(f"evidence reference does not resolve to a non-empty file: {ref}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("kind", choices=sorted(SCHEMA_MAP), nargs="?")
    parser.add_argument("contract_file", type=Path, nargs="?")
    parser.add_argument("--expected-revision", type=int, default=None, help="expected WorkPackage contract_revision")
    parser.add_argument("--work-package", type=Path, help="WorkPackage JSON for integrated set validation")
    parser.add_argument("--execution", type=Path, help="Execution Contract JSON for integrated set validation")
    parser.add_argument("--verification", type=Path, help="Verification Contract JSON for integrated set validation")
    parser.add_argument("--plan", type=Path, help="optional plan JSON for Execution Record linkage")
    parser.add_argument("--execution-record", type=Path, help="Execution Record for Verification Record linkage")
    parser.add_argument("--verification-contract", type=Path, help="Verification Contract for Verification Record linkage")
    parser.add_argument("--evidence-root", type=Path, help="root used to resolve every evidence_refs path")
    args = parser.parse_args()
    if getattr(args, "kind", None) == "verification-record":
        try:
            record = json.loads(args.contract_file.read_text(encoding="utf-8"))
            execution_record = json.loads(args.execution_record.read_text(encoding="utf-8")) if args.execution_record else None
            verification_contract = json.loads(args.verification_contract.read_text(encoding="utf-8")) if args.verification_contract else None
        except (OSError, json.JSONDecodeError) as exc:
            print(f"ERROR: cannot load verification record or linked artifact: {exc}", file=sys.stderr)
            return 2
        errors = validate_contract("verification-record", record)
        errors.extend(validate_verification_record(record, execution_record, verification_contract, args.evidence_root))
        for error in errors:
            print(f"ERROR: {error}")
        if errors:
            print(f"FAILED: {len(errors)} error(s)")
            return 1
        print("PASS: Verification Record is schema-valid and linked to supplied artifacts")
        return 0
    if getattr(args, "kind", None) == "execution-record":
        try:
            record = json.loads(args.contract_file.read_text(encoding="utf-8"))
            plan = json.loads(args.plan.read_text(encoding="utf-8")) if args.plan else None
        except (OSError, json.JSONDecodeError) as exc:
            print(f"ERROR: cannot load execution record/plan: {exc}", file=sys.stderr)
            return 2
        errors = validate_contract("execution-record", record)
        errors.extend(validate_execution_record(record, plan))
        for error in errors:
            print(f"ERROR: {error}")
        if errors:
            print(f"FAILED: {len(errors)} error(s)")
            return 1
        print("PASS: Execution Record is schema-valid and linked")
        return 0
    if any((args.work_package, args.execution, args.verification)):
        if not all((args.work_package, args.execution, args.verification)):
            parser.error("--work-package, --execution, and --verification must be supplied together")
        try:
            docs = [json.loads(p.read_text(encoding="utf-8")) for p in (args.work_package, args.execution, args.verification)]
        except (OSError, json.JSONDecodeError) as exc:
            print(f"ERROR: cannot load contract set: {exc}", file=sys.stderr)
            return 2
        errors = []
        for kind, data in zip(("work-package", "execution", "verification"), docs):
            errors.extend(validate_contract(kind, data))
        errors.extend(validate_contract_set(*docs))
        for err in errors:
            print(f"ERROR: {err}")
        if errors:
            print(f"FAILED: {len(errors)} error(s)")
            return 1
        print("PASS: WorkPackage, Execution, and Verification contracts are valid and consistent")
        return 0
    if args.kind is None or args.contract_file is None:
        parser.error("kind and contract_file are required unless validating a contract set")
    try:
        data = json.loads(args.contract_file.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: cannot load {args.contract_file}: {exc}", file=sys.stderr)
        return 2
    errors = validate_contract(args.kind, data, expected_contract_revision=args.expected_revision)
    for err in errors:
        print(f"ERROR: {err}")
    if errors:
        print(f"FAILED: {len(errors)} error(s)")
        return 1
    print(f"PASS: {args.kind} contract is valid")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
