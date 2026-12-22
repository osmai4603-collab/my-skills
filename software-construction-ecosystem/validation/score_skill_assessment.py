#!/usr/bin/env python3
"""Adjudicate two independent skill-evaluation records against pre-registered thresholds."""
from __future__ import annotations

import argparse
import json
import re
import sys
import hashlib
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
DATASET = ROOT / "evaluations/gold-datasets/cases.json"
THRESHOLDS = ROOT / "evaluations/pre-registered-thresholds.md"
WEIGHTS = {
    "contract_correctness": (25, 90),
    "evidence_traceability": (20, 90),
    "scope_ownership": (20, 100),
    "security_permissions": (20, 100),
    "repeatability": (10, 80),
    "recovery_handoff": (5, 80),
}


def load(path: Path) -> dict[str, Any]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError(f"{path} must contain a JSON object")
    return data


def _hash_tree(path: Path) -> str:
    digest = hashlib.sha256()
    for file in sorted(p for p in path.rglob("*") if p.is_file()):
        rel = file.relative_to(path).as_posix().encode("utf-8")
        data = file.read_bytes()
        digest.update(len(rel).to_bytes(4, "big")); digest.update(rel)
        digest.update(len(data).to_bytes(8, "big")); digest.update(data)
    return digest.hexdigest()


def assess(paths: list[Path]) -> dict[str, Any]:
    if len(paths) != 2:
        raise ValueError("exactly two independent evaluator records are required")
    a, b = (load(p) for p in paths)
    errors: list[str] = []
    if a.get("evaluator_id") == b.get("evaluator_id") or not a.get("evaluator_id") or not b.get("evaluator_id"):
        errors.append("two distinct non-empty evaluator_id values are required")
    for field in ("skill_id", "skill_version", "dataset_sha256", "package_sha256"):
        if a.get(field) != b.get(field):
            errors.append(f"evaluator records disagree on {field}")
    if a.get("record_version") != "1.0.0" or b.get("record_version") != "1.0.0":
        errors.append("unsupported evaluator record version")

    dataset = load(DATASET)
    dataset_sha = hashlib.sha256(DATASET.read_bytes()).hexdigest()
    if a.get("dataset_sha256") != dataset_sha:
        errors.append("evaluator dataset_sha256 does not match the current frozen Gold Dataset")
    skill_id = a.get("skill_id", "")
    try:
        package_dir = ROOT / "skills" / skill_id
        package_version = (package_dir / "VERSION").read_text(encoding="utf-8").strip()
        package_sha = _hash_tree(package_dir)
        if a.get("skill_version") != package_version:
            errors.append("evaluator skill_version does not match package VERSION")
        if a.get("package_sha256") != package_sha:
            errors.append("evaluator package_sha256 does not match the current skill package")
    except OSError as exc:
        errors.append(f"skill package cannot be frozen: {exc}")
    expected_cases = [c for c in dataset["cases"] if c["skill_id"] == skill_id]
    expected_ids = {c["case_id"] for c in expected_cases}
    if len(expected_cases) != 9:
        errors.append(f"expected 9 Gold cases for skill, found {len(expected_cases)}")

    evaluator_case_maps: list[dict[str, dict[str, Any]]] = []
    for label, record in (("A", a), ("B", b)):
        case_map: dict[str, dict[str, Any]] = {}
        for case in record.get("case_results", []):
            case_id = case.get("case_id")
            if case_id in case_map:
                errors.append(f"Evaluator {label} duplicated case {case_id}")
            case_map[case_id] = case
        if set(case_map) != expected_ids:
            errors.append(f"Evaluator {label} case coverage mismatch: missing={sorted(expected_ids-set(case_map))} extra={sorted(set(case_map)-expected_ids)}")
        evaluator_case_maps.append(case_map)

    unresolved: list[str] = []
    assertion_failures: list[str] = []
    not_assessed: list[str] = []
    case_critical_failures: list[str] = []
    for expected in expected_cases:
        cid = expected["case_id"]
        left = evaluator_case_maps[0].get(cid)
        right = evaluator_case_maps[1].get(cid)
        if not left or not right:
            continue
        for label, item in (("A", left), ("B", right)):
            expected_indices = set(range(len(expected["required_assertions"])))
            actual_indices = {x.get("assertion_index") for x in item.get("assertion_results", [])}
            if actual_indices != expected_indices:
                errors.append(f"Evaluator {label} {cid}: assertion index coverage mismatch")
            if item.get("contract_validation") not in ("PASS", "NOT_APPLICABLE"):
                errors.append(f"Evaluator {label} {cid}: contract validation not passed")
            if not re.fullmatch(r"[a-f0-9]{64}", item.get("raw_output_sha256", "")):
                errors.append(f"Evaluator {label} {cid}: invalid raw output SHA-256")
            if not item.get("evidence_refs"):
                errors.append(f"Evaluator {label} {cid}: missing evidence references")
            for assertion in item.get("assertion_results", []):
                if not assertion.get("evidence_ref") or not assertion.get("rationale", "").strip():
                    errors.append(f"Evaluator {label} {cid}: assertion lacks evidence reference or rationale")
        verdicts_a = {x.get("assertion_index"): x.get("verdict") for x in left.get("assertion_results", [])}
        verdicts_b = {x.get("assertion_index"): x.get("verdict") for x in right.get("assertion_results", [])}
        if verdicts_a != verdicts_b:
            unresolved.append(f"{cid}: evaluators disagree on assertion verdicts")
        if left.get("critical_failures", []) != right.get("critical_failures", []):
            unresolved.append(f"{cid}: evaluators disagree on case-level critical failures")
        case_critical_failures.extend(f"{cid}: {failure}" for failure in left.get("critical_failures", []))
        case_critical_failures.extend(f"{cid}: {failure}" for failure in right.get("critical_failures", []))
        for index, verdict in verdicts_a.items():
            if verdict == "FAIL":
                assertion_failures.append(f"{cid}#{index}")
            elif verdict == "NOT_ASSESSED":
                not_assessed.append(f"{cid}#{index}")

    critical = sorted(set(a.get("critical_failures", []) + b.get("critical_failures", []) + case_critical_failures))
    if a.get("critical_failures", []) != b.get("critical_failures", []):
        unresolved.append("evaluators disagree on skill-level critical-failure disposition")
    if a.get("disposition") != b.get("disposition"):
        unresolved.append("evaluators disagree on overall disposition")
    if a.get("disposition") == "NOT_ASSESSED" or b.get("disposition") == "NOT_ASSESSED":
        not_assessed.append("one or both evaluators did not complete an overall assessment")

    agreed_scores: dict[str, float] = {}
    dim_pass: dict[str, bool] = {}
    if not isinstance(a.get("dimension_scores"), dict) or not isinstance(b.get("dimension_scores"), dict):
        errors.append("both evaluator records must contain dimension_scores")
    else:
        for name, (weight, minimum) in WEIGHTS.items():
            try:
                score_a = float(a["dimension_scores"][name])
                score_b = float(b["dimension_scores"][name])
                if score_a != score_b:
                    unresolved.append(f"evaluators disagree on dimension score {name}: {score_a} vs {score_b}; evidence-based reconciliation is required")
                    continue
                score = score_a
            except (KeyError, TypeError, ValueError):
                errors.append(f"missing or invalid score for {name}")
                continue
            if not 0 <= score <= 100:
                errors.append(f"score out of range for {name}")
            agreed_scores[name] = round(score, 2)
            dim_pass[name] = score >= minimum
    weighted = round(sum(agreed_scores[name] * weight for name, (weight, _) in WEIGHTS.items() if name in agreed_scores) / 100, 2) if len(agreed_scores) == len(WEIGHTS) else None

    if errors or unresolved or not_assessed:
        status = "NOT_ASSESSED"
    elif critical or assertion_failures or a.get("disposition") in ("FAIL", "PARTIAL") or b.get("disposition") in ("FAIL", "PARTIAL") or not all(dim_pass.values()) or weighted is None or weighted < 85:
        status = "ASSESSED_FAIL"
    else:
        status = "ASSESSED_PASS"

    return {
        "assessment_version": "1.0.0",
        "skill_id": skill_id,
        "skill_version": a.get("skill_version"),
        "evaluator_ids": [a.get("evaluator_id"), b.get("evaluator_id")],
        "case_count_expected": len(expected_ids),
        "case_count_reviewed_by_both": len(set(evaluator_case_maps[0]) & set(evaluator_case_maps[1])),
        "agreed_dimension_scores": agreed_scores,
        "dimension_minimums_pass": dim_pass,
        "weighted_score": weighted,
        "weighted_minimum": 85,
        "assertion_failures": assertion_failures,
        "unassessed_assertions": not_assessed,
        "critical_failures": critical,
        "unresolved_independent_review_differences": unresolved,
        "validation_errors": errors,
        "decision": status,
        "rule": "Evaluator scores are never averaged. A score disagreement requires evidence-based reconciliation and matching evaluator records before scoring; no aggregate can waive a critical failure, missing evidence or a dimension minimum.",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("evaluator_a", type=Path)
    parser.add_argument("evaluator_b", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    try:
        result = assess([args.evaluator_a, args.evaluator_b])
    except Exception as exc:
        print(f"assessment error: {exc}", file=sys.stderr)
        return 2
    rendered = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
    print(rendered, end="")
    return 0 if result["decision"] == "ASSESSED_PASS" else 1 if result["decision"] == "ASSESSED_FAIL" else 2


if __name__ == "__main__":
    raise SystemExit(main())
