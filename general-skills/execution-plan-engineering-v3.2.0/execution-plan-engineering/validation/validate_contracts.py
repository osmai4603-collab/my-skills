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
    "adr": CONTRACTS_DIR / "adr.schema.json",
}


def validate_contract(kind: str, data: dict[str, Any], root: Path = ROOT) -> list[str]:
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
        if data.get("work_purpose") == "ENABLER" and not str(data.get("enabler_rationale") or "").strip():
            errors.append("ENABLER WorkPackage requires a non-empty enabler_rationale")
        dur = data.get("duration_estimate")
        if isinstance(dur, dict) and not (dur["min"] <= dur["likely"] <= dur["max"]):
            errors.append("duration_estimate must satisfy min <= likely <= max")
    elif kind == "execution":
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
        if data.get("overall_verdict") == "PASS":
            if any(cr.get("verdict") != "PASS" or not cr.get("evidence_refs") for cr in data.get("criterion_results", [])):
                errors.append("overall_verdict=PASS requires every criterion_result to be PASS with evidence_refs")
    elif kind == "adr":
        option_ids = {o.get("option_id") for o in data.get("options", [])}
        if data.get("selected_option") not in option_ids:
            errors.append(f"selected_option {data.get('selected_option')!r} must match one of the defined options")
        if data.get("status") == "APPROVED" and not str(data.get("approved_by") or "").strip():
            errors.append("APPROVED ADR requires approved_by")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("kind", choices=sorted(SCHEMA_MAP))
    parser.add_argument("contract_file", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.contract_file.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: cannot load {args.contract_file}: {exc}", file=sys.stderr)
        return 2
    errors = validate_contract(args.kind, data)
    for err in errors:
        print(f"ERROR: {err}")
    if errors:
        print(f"FAILED: {len(errors)} error(s)")
        return 1
    print(f"PASS: {args.kind} contract is valid")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
