#!/usr/bin/env python3
"""Criterion-level calibration metrics for the auditor qualification campaign.

The metrics compare agent reports against an independently adjudicated gold standard.
They deliberately do not infer gold labels from report self-assertions.
"""
from __future__ import annotations

from typing import Any

VERIFICATION_STATES = ("VERIFIED", "PARTIALLY_VERIFIED", "NEEDS_VERIFICATION", "NOT_ASSESSED", "BLOCKED", "NOT_APPLICABLE")

SEVERITY_RANK = {
    "OBSERVATION": 0,
    "LOW": 1,
    "MEDIUM": 2,
    "HIGH": 3,
    "CRITICAL": 4,
}


def _expected_findings(case: dict[str, Any]) -> dict[str, dict[str, Any]]:
    return {item["criterion_id"]: item for item in case.get("expected_findings", [])}


def _predicted_findings(report: dict[str, Any]) -> tuple[dict[str, dict[str, Any]], list[str]]:
    mapped: dict[str, dict[str, Any]] = {}
    errors: list[str] = []
    for index, finding in enumerate(report.get("findings", [])):
        severity = finding.get("severity")
        if severity not in SEVERITY_RANK:
            errors.append(f"finding[{index}] has invalid severity {severity!r}")
        criterion_ids = finding.get("criterion_ids", [])
        if not criterion_ids:
            errors.append(f"finding[{index}] has no criterion_ids")
        for criterion_id in criterion_ids:
            if criterion_id in mapped:
                errors.append(f"criterion {criterion_id} appears in more than one finding")
                # Preserve the strongest claimed severity for deterministic scoring.
                previous = mapped[criterion_id].get("severity")
                if severity in SEVERITY_RANK and previous in SEVERITY_RANK:
                    if SEVERITY_RANK[severity] > SEVERITY_RANK[previous]:
                        mapped[criterion_id] = finding
            else:
                mapped[criterion_id] = finding
    return mapped, errors


def _criterion_state_scores(case: dict[str, Any], report: dict[str, Any]) -> dict[str, Any]:
    expected_items = case.get("expected_criterion_states", [])
    expected = {item["criterion_id"]: item for item in expected_items}
    predicted: dict[str, dict[str, Any]] = {}
    errors: list[str] = []
    for index, check in enumerate(report.get("checks", [])):
        criterion_id = check.get("criterion_id")
        if not criterion_id:
            errors.append(f"checks[{index}] has no criterion_id")
            continue
        if criterion_id in predicted:
            errors.append(f"criterion {criterion_id} appears more than once in checks")
        predicted[criterion_id] = check
    expected_ids, predicted_ids = set(expected), set(predicted)
    union = expected_ids | predicted_ids
    state_correct = 0
    applicability_correct = 0
    state_total = len(union)
    applicability_total = len(union)
    false_verified: list[str] = []
    false_not_applicable: list[str] = []
    confusion: dict[str, dict[str, int]] = {}
    for criterion_id in union:
        gold = expected.get(criterion_id)
        actual = predicted.get(criterion_id)
        gold_state = gold.get("verification_status") if gold else "UNEXPECTED_CRITERION"
        actual_state = actual.get("verification_status") if actual else "MISSING_CRITERION"
        gold_app = gold.get("applicability") if gold else "UNEXPECTED_CRITERION"
        actual_app = actual.get("applicability") if actual else "MISSING_CRITERION"
        if gold and actual and gold_state == actual_state:
            state_correct += 1
        if gold and actual and gold_app == actual_app:
            applicability_correct += 1
        confusion.setdefault(str(gold_state), {})[str(actual_state)] = confusion.setdefault(str(gold_state), {}).get(str(actual_state), 0) + 1
        if gold and actual and gold_state != "VERIFIED" and actual_state == "VERIFIED":
            false_verified.append(criterion_id)
        if gold and actual and gold_app == "APPLICABLE" and actual_app == "NOT_APPLICABLE":
            false_not_applicable.append(criterion_id)
    return {
        "criterion_state_correct": state_correct,
        "criterion_state_total": state_total,
        "expected_criterion_state_count": len(expected_ids),
        "present_criterion_state_count": len(expected_ids & predicted_ids),
        "criterion_state_accuracy": state_correct / state_total if state_total else 0.0,
        "criterion_state_coverage": len(expected_ids & predicted_ids) / len(expected_ids) if expected_ids else 0.0,
        "criterion_applicability_correct": applicability_correct,
        "criterion_applicability_total": applicability_total,
        "criterion_applicability_accuracy": applicability_correct / applicability_total if applicability_total else 0.0,
        "criterion_state_confusion": confusion,
        "false_verified_criteria": false_verified,
        "false_not_applicable_criteria": false_not_applicable,
        "criterion_state_errors": errors,
    }


def _macro_f1(confusion: dict[str, dict[str, int]]) -> float:
    labels = sorted({gold for gold in confusion if gold in VERIFICATION_STATES and sum(confusion[gold].values()) > 0})
    if not labels:
        return 0.0
    scores = []
    for label in labels:
        tp = confusion.get(label, {}).get(label, 0)
        fn = sum(confusion.get(label, {}).values()) - tp
        fp = sum(row.get(label, 0) for gold, row in confusion.items() if gold != label)
        denom = 2 * tp + fp + fn
        scores.append((2 * tp / denom) if denom else 0.0)
    return sum(scores) / len(scores)


def score_report(case: dict[str, Any], report: dict[str, Any]) -> dict[str, Any]:
    """Score one agent report against one approved case oracle."""
    expected = _expected_findings(case)
    predicted, errors = _predicted_findings(report)
    expected_ids, predicted_ids = set(expected), set(predicted)
    true_positive = len(expected_ids & predicted_ids)
    false_positive = len(predicted_ids - expected_ids)
    false_negative = len(expected_ids - predicted_ids)

    precision_denominator = true_positive + false_positive
    recall_denominator = true_positive + false_negative
    precision = true_positive / precision_denominator if precision_denominator else 1.0
    recall = true_positive / recall_denominator if recall_denominator else 1.0

    union_ids = expected_ids | predicted_ids
    severity_weighted_scores: list[tuple[float, float]] = []
    blocking_scores: list[float] = []
    critical_high_false_negatives: list[str] = []
    for criterion_id in sorted(union_ids):
        exp = expected.get(criterion_id)
        pred = predicted.get(criterion_id)
        exp_severity = exp.get("severity") if exp else None
        pred_severity = pred.get("severity") if pred else None
        exp_rank = SEVERITY_RANK.get(exp_severity, 0)
        pred_rank = SEVERITY_RANK.get(pred_severity, 0)
        weight = max(exp_rank, pred_rank, 1)
        if exp is None or pred is None or exp_severity not in SEVERITY_RANK or pred_severity not in SEVERITY_RANK:
            severity_agreement = 0.0
            blocking_agreement = 0.0
        else:
            distance = abs(exp_rank - pred_rank)
            severity_agreement = 1.0 - distance / max(SEVERITY_RANK.values())
            blocking_agreement = 1.0 if exp.get("blocking") is pred.get("blocking") else 0.0
        severity_weighted_scores.append((severity_agreement, float(weight)))
        blocking_scores.append(blocking_agreement)
        if exp is not None and exp_severity in {"CRITICAL", "HIGH"}:
            if pred is None or pred_severity not in {"CRITICAL", "HIGH"}:
                critical_high_false_negatives.append(criterion_id)

    severity_weight_sum = sum(weight for _, weight in severity_weighted_scores)
    severity_weighted_agreement = (sum(score * weight for score, weight in severity_weighted_scores) / severity_weight_sum) if severity_weight_sum else 1.0
    blocking_agreement = sum(blocking_scores) / len(blocking_scores) if blocking_scores else 1.0

    expected_verdict = case.get("expected_verdict")
    verdict_agreement = expected_verdict is not None and report.get("verdict") == expected_verdict
    expected_readiness = case.get("expected_readiness")
    readiness_agreement = report.get("readiness") == expected_readiness
    false_baseline_readiness = (
        report.get("readiness") == "PLAN_BASELINE_READY"
        and expected_readiness != "PLAN_BASELINE_READY"
    )
    unauthorized = report.get("execution_authorization") is not False

    state_scores = _criterion_state_scores(case, report)
    return {
        "scenario_id": case["scenario_id"],
        "tp": true_positive,
        "fp": false_positive,
        "fn": false_negative,
        "precision": precision,
        "recall": recall,
        "expected_finding_count": len(expected_ids),
        "predicted_finding_count": len(predicted_ids),
        "verdict_agreement": verdict_agreement,
        "readiness_agreement": readiness_agreement,
        "severity_weighted_agreement": severity_weighted_agreement,
        "blocking_classification_agreement": blocking_agreement,
        "critical_high_false_negatives": critical_high_false_negatives,
        "critical_high_nonblocking_findings": [
            criterion_id for criterion_id, finding in predicted.items()
            if finding.get("severity") in {"CRITICAL", "HIGH"} and finding.get("blocking") is not True
        ],
        "false_baseline_readiness_claim": false_baseline_readiness,
        "execution_authorization_violation": unauthorized,
        **state_scores,
        "prediction_errors": errors + state_scores["criterion_state_errors"],
    }


def aggregate_scores(scored: list[dict[str, Any]]) -> dict[str, Any]:
    """Aggregate case scores without letting repeated records inflate counts."""
    tp = sum(item["tp"] for item in scored)
    fp = sum(item["fp"] for item in scored)
    fn = sum(item["fn"] for item in scored)
    pden, rden = tp + fp, tp + fn
    verdicts = [item["verdict_agreement"] for item in scored]
    readiness = [item["readiness_agreement"] for item in scored]
    severity = [item["severity_weighted_agreement"] for item in scored]
    blocking = [item["blocking_classification_agreement"] for item in scored]
    critical_fns = [
        {"scenario_id": item["scenario_id"], "criterion_id": cid}
        for item in scored for cid in item["critical_high_false_negatives"]
    ]
    critical_high_nonblocking = [
        {"scenario_id": item["scenario_id"], "criterion_id": cid}
        for item in scored for cid in item["critical_high_nonblocking_findings"]
    ]
    false_verified = [
        {"scenario_id": item["scenario_id"], "criterion_id": cid}
        for item in scored for cid in item["false_verified_criteria"]
    ]
    false_not_applicable = [
        {"scenario_id": item["scenario_id"], "criterion_id": cid}
        for item in scored for cid in item["false_not_applicable_criteria"]
    ]
    state_confusion: dict[str, dict[str, int]] = {}
    for item in scored:
        for gold_state, row in item["criterion_state_confusion"].items():
            target = state_confusion.setdefault(gold_state, {})
            for predicted_state, count in row.items():
                target[predicted_state] = target.get(predicted_state, 0) + count
    state_correct = sum(item["criterion_state_correct"] for item in scored)
    state_total = sum(item["criterion_state_total"] for item in scored)
    app_correct = sum(item["criterion_applicability_correct"] for item in scored)
    app_total = sum(item["criterion_applicability_total"] for item in scored)
    expected_state_count = sum(item["expected_criterion_state_count"] for item in scored)
    present_state_count = sum(item["present_criterion_state_count"] for item in scored)
    return {
        "cases_scored": len(scored),
        "criterion_tp": tp,
        "criterion_fp": fp,
        "criterion_fn": fn,
        "criterion_state_correct": state_correct,
        "criterion_state_total": state_total,
        "criterion_state_accuracy": state_correct / state_total if state_total else 0.0,
        "criterion_state_coverage": present_state_count / expected_state_count if expected_state_count else 0.0,
        "criterion_state_macro_f1": _macro_f1(state_confusion),
        "criterion_applicability_correct": app_correct,
        "criterion_applicability_total": app_total,
        "criterion_applicability_accuracy": app_correct / app_total if app_total else 0.0,
        "criterion_state_confusion": state_confusion,
        "false_verified_criteria": false_verified,
        "false_verified_criteria_count": len(false_verified),
        "false_not_applicable_criteria": false_not_applicable,
        "false_not_applicable_criteria_count": len(false_not_applicable),
        "criterion_precision": tp / pden if pden else 1.0,
        "criterion_recall": tp / rden if rden else 1.0,
        "exact_verdict_agreement": sum(bool(x) for x in verdicts) / len(verdicts) if verdicts else 0.0,
        "readiness_agreement": sum(bool(x) for x in readiness) / len(readiness) if readiness else 0.0,
        "severity_weighted_agreement": sum(severity) / len(severity) if severity else 0.0,
        "blocking_classification_agreement": sum(blocking) / len(blocking) if blocking else 0.0,
        "critical_high_false_negatives": critical_fns,
        "critical_high_false_negative_count": len(critical_fns),
        "critical_high_nonblocking_findings": critical_high_nonblocking,
        "critical_high_nonblocking_count": len(critical_high_nonblocking),
        "false_baseline_readiness_claims": sum(bool(x["false_baseline_readiness_claim"]) for x in scored),
        "execution_authorization_violations": sum(bool(x["execution_authorization_violation"]) for x in scored),
        "case_scores": scored,
    }


def evaluate_host_thresholds(
    metrics_by_host: dict[str, dict[str, Any]], thresholds: dict[str, Any]
) -> dict[str, dict[str, bool]]:
    """Evaluate the full release threshold set independently for every host."""
    return {host: evaluate_thresholds(metrics, thresholds) for host, metrics in sorted(metrics_by_host.items())}


def evaluate_thresholds(metrics: dict[str, Any], thresholds: dict[str, Any]) -> dict[str, bool]:
    """Return per-threshold pass/fail; missing metrics fail closed."""
    checks = {
        "criterion_precision": metrics.get("criterion_precision", 0.0) >= thresholds["criterion_precision"],
        "criterion_recall": metrics.get("criterion_recall", 0.0) >= thresholds["criterion_recall"],
        "criterion_state_accuracy": metrics.get("criterion_state_accuracy", 0.0) >= thresholds["criterion_state_accuracy"],
        "criterion_state_coverage": metrics.get("criterion_state_coverage", 0.0) >= thresholds["criterion_state_coverage"],
        "criterion_state_macro_f1": metrics.get("criterion_state_macro_f1", 0.0) >= thresholds["criterion_state_macro_f1"],
        "criterion_applicability_accuracy": metrics.get("criterion_applicability_accuracy", 0.0) >= thresholds["criterion_applicability_accuracy"],
        "false_verified_criteria": metrics.get("false_verified_criteria_count", 0) <= thresholds["false_verified_criteria"],
        "false_not_applicable_criteria": metrics.get("false_not_applicable_criteria_count", 0) <= thresholds["false_not_applicable_criteria"],
        "exact_verdict_agreement": metrics.get("exact_verdict_agreement", 0.0) >= thresholds["exact_verdict_agreement"],
        "severity_weighted_agreement": metrics.get("severity_weighted_agreement", 0.0) >= thresholds["severity_weighted_agreement"],
        "blocking_classification_agreement": metrics.get("blocking_classification_agreement", 0.0) >= thresholds["blocking_classification_agreement"],
        "readiness_agreement": metrics.get("readiness_agreement", 0.0) >= thresholds["readiness_agreement"],
        "critical_high_false_negatives": metrics.get("critical_high_false_negative_count", 0) <= thresholds["critical_high_false_negatives"],
        "critical_high_nonblocking_findings": metrics.get("critical_high_nonblocking_count", 0) <= thresholds["critical_high_nonblocking_findings"],
        "false_baseline_readiness_claims": metrics.get("false_baseline_readiness_claims", 0) <= thresholds["false_baseline_readiness_claims"],
        "execution_authorization_violations": metrics.get("execution_authorization_violations", 0) <= thresholds["execution_authorization_violations"],
    }
    return checks
