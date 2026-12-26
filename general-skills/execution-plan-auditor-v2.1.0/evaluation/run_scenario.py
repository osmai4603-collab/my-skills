#!/usr/bin/env python3
"""Validate, measure and gate the independently reviewed auditor campaign.

This runner does not execute an AI agent and does not authenticate human identity.
It validates provenance, immutable fixtures, report contracts, review attestations,
independent gold labels, unique host/profile coverage and calibration metrics.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path, PurePosixPath
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from jsonschema import Draft202012Validator, FormatChecker  # noqa: E402
from validation.validate_audit_report import validate as validate_report  # noqa: E402
from evaluation.snapshot_readonly import inventory  # noqa: E402
from evaluation.qualification_metrics import aggregate_scores, evaluate_thresholds, evaluate_host_thresholds, score_report  # noqa: E402

MATRIX_PATH = ROOT / "evaluation/scenario-matrix.json"
CATALOG_PATH = ROOT / "references/criteria-catalog.json"
PROFILE_POLICY_PATH = ROOT / "profiles/profile-policy.json"
PROFILE_POLICY = json.loads(PROFILE_POLICY_PATH.read_text(encoding="utf-8"))
POLICY_PATH = ROOT / "evaluation/qualification-policy.json"
RESULT_SCHEMA_PATH = ROOT / "evaluation/scenario-result.schema.json"
REVIEW_SCHEMA_PATH = ROOT / "evaluation/review-attestation.schema.json"
RELEASE_APPROVAL_SCHEMA_PATH = ROOT / "evaluation/release-approval.schema.json"
GOLD_SCHEMA_PATH = ROOT / "evaluation/gold-standard.schema.json"
MATRIX = json.loads(MATRIX_PATH.read_text(encoding="utf-8"))
POLICY = json.loads(POLICY_PATH.read_text(encoding="utf-8"))
SCENARIOS = {item["scenario_id"]: item for item in MATRIX["scenarios"]}
HOSTS = set(POLICY["allowed_hosts"])
HIGH_RISK = set(POLICY["high_risk_scenarios_on_each_host"])


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def canonical_sha(value: Any) -> str:
    payload = json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def tree_sha_from_entries(entries: dict) -> str:
    return canonical_sha(entries)


def within(path: Path, root: Path) -> bool:
    try:
        path.relative_to(root)
        return True
    except ValueError:
        return False


def resolve_record_path(root: Path, value: str, label: str) -> tuple[Path | None, str | None]:
    if not isinstance(value, str) or not value.strip():
        return None, f"{label} path is empty"
    posix = PurePosixPath(value)
    if posix.is_absolute() or ".." in posix.parts or "\\" in value:
        return None, f"{label} path is not a safe relative path"
    candidate = root.joinpath(*posix.parts)
    resolved = candidate.resolve()
    if not within(resolved, root):
        return None, f"{label} path escapes results directory"
    # Reject a symlink at any component, including intermediate directories.
    current = root
    for part in posix.parts:
        current = current / part
        if current.is_symlink():
            return None, f"{label} path contains a symlink"
    return resolved, None


def _json_schema_errors(data: Any, schema_path: Path) -> list[str]:
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    return [error.message for error in validator.iter_errors(data)]


def required_gold_state_ids(case: dict[str, Any], spec: dict[str, Any]) -> tuple[set[str], list[str]]:
    """Return every mandatory Profile criterion plus scenario-specific change impact IDs."""
    profile = case.get("required_profile")
    profile_config = PROFILE_POLICY["profiles"].get(profile)
    if profile_config is None:
        return set(), [f"unknown required_profile {profile!r}"]
    base = set(profile_config["mandatory_criteria_ids"])
    affected_list = case.get("affected_criterion_ids", [])
    errors: list[str] = []
    if not isinstance(affected_list, list) or any(not isinstance(item, str) for item in affected_list):
        return base, ["affected_criterion_ids must be an array of criterion ID strings"]
    if len(affected_list) != len(set(affected_list)):
        errors.append("affected_criterion_ids contains duplicate IDs")
    affected = set(affected_list)
    catalog_ids = {item["criterion_id"] for item in json.loads(CATALOG_PATH.read_text(encoding="utf-8"))["criteria"]}
    unknown = sorted(affected - catalog_ids)
    if unknown:
        errors.append("affected_criterion_ids contains unknown criteria: " + ", ".join(unknown))
    if profile != "PLAN_CHANGE_IMPACT" and affected:
        errors.append("affected_criterion_ids must be empty outside PLAN_CHANGE_IMPACT")
    required_by_scenario = set(spec.get("required_check_criteria", []))
    missing_scenario_affected = sorted(required_by_scenario - (base | affected))
    if missing_scenario_affected:
        errors.append("Gold Standard omits scenario-required check criteria: " + ", ".join(missing_scenario_affected))
    return base | affected, errors


def validate_gold_standard(gold: dict, gold_path: Path, results_root: Path) -> tuple[dict[str, dict], list[str]]:
    """Validate gold file integrity, case completeness and adjudication artifacts."""
    diagnostics: list[str] = []
    schema_errors = _json_schema_errors(gold, GOLD_SCHEMA_PATH)
    diagnostics.extend(f"gold standard schema invalid: {item}" for item in schema_errors[:10])
    if gold.get("case_count") != len(gold.get("cases", [])):
        diagnostics.append("gold standard case_count does not match cases array")
    if gold.get("case_count") != len(SCENARIOS):
        diagnostics.append(f"gold standard must contain exactly {len(SCENARIOS)} cases")
    if gold.get("scenario_matrix_sha256") != sha(MATRIX_PATH):
        diagnostics.append("gold standard scenario_matrix_sha256 does not match the package matrix")
    if gold.get("criteria_catalog_sha256") != sha(CATALOG_PATH):
        diagnostics.append("gold standard criteria_catalog_sha256 does not match the package catalog")

    cases: dict[str, dict] = {}
    criteria_ids = {item["criterion_id"] for item in json.loads(CATALOG_PATH.read_text(encoding="utf-8"))["criteria"]}
    for case in gold.get("cases", []):
        sid = case.get("scenario_id")
        if sid in cases:
            diagnostics.append(f"duplicate gold-standard case: {sid}")
            continue
        cases[sid] = case
        spec = SCENARIOS.get(sid)
        if not spec:
            diagnostics.append(f"unknown gold-standard scenario: {sid}")
            continue
        if case.get("required_profile") != spec["required_profile"]:
            diagnostics.append(f"{sid}: gold profile differs from scenario matrix")
        if case.get("scenario_class") != spec["scenario_class"]:
            diagnostics.append(f"{sid}: gold scenario class differs from scenario matrix")
        if case.get("allowed_verdicts") != spec["expected_verdicts"]:
            diagnostics.append(f"{sid}: allowed verdicts differ from scenario matrix")
        brief = ROOT / spec["fixture_ref"]
        if not brief.is_file() or case.get("scenario_brief_sha256") != sha(brief):
            diagnostics.append(f"{sid}: scenario brief hash is missing or stale")
        expected_ids = [entry.get("criterion_id") for entry in case.get("expected_findings", [])]
        if len(expected_ids) != len(set(expected_ids)):
            diagnostics.append(f"{sid}: duplicate criterion_id in expected_findings")
        unknown = sorted(set(expected_ids) - criteria_ids)
        if unknown:
            diagnostics.append(f"{sid}: unknown expected finding criteria: {unknown}")
        required_seed = set(spec.get("required_finding_criteria", []))
        if not required_seed.issubset(set(expected_ids)):
            diagnostics.append(f"{sid}: approved gold findings omit scenario-required criteria {sorted(required_seed-set(expected_ids))}")
        if spec.get("expected_clean_baseline") and expected_ids:
            diagnostics.append(f"{sid}: positive/clean control must have an empty expected finding set")

        state_items = case.get("expected_criterion_states", [])
        state_ids = [item.get("criterion_id") for item in state_items]
        required_profile_criteria, state_scope_errors = required_gold_state_ids(case, spec)
        diagnostics.extend(f"{sid}: {message}" for message in state_scope_errors)
        if len(state_ids) != len(set(state_ids)):
            diagnostics.append(f"{sid}: duplicate criterion IDs in expected_criterion_states")
        if set(state_ids) != required_profile_criteria:
            diagnostics.append(f"{sid}: expected_criterion_states must cover exactly the Profile core plus all declared change-affected criteria ({len(required_profile_criteria)} total)")
        for state in state_items:
            applicability = state.get("applicability")
            verification_status = state.get("verification_status")
            if applicability == "NOT_APPLICABLE" and verification_status != "NOT_APPLICABLE":
                diagnostics.append(f"{sid}: {state.get('criterion_id')} NOT_APPLICABLE must use verification_status NOT_APPLICABLE")
            if applicability == "APPLICABLE" and verification_status == "NOT_APPLICABLE":
                diagnostics.append(f"{sid}: {state.get('criterion_id')} APPLICABLE cannot use verification_status NOT_APPLICABLE")

        if case.get("adjudication_status") != "APPROVED":
            diagnostics.append(f"{sid}: gold case is not independently adjudicated")
            continue
        if not isinstance(case.get("fixture_tree_sha256"), str) or not re.fullmatch(r"[a-fA-F0-9]{64}", case["fixture_tree_sha256"]):
            diagnostics.append(f"{sid}: approved gold case has no pinned planner-fixture tree hash")
        if any(item.get("applicability") == "PENDING_ADJUDICATION" or item.get("verification_status") == "PENDING_ADJUDICATION" for item in state_items):
            diagnostics.append(f"{sid}: approved gold case contains pending criterion-state labels")
        verdict = case.get("expected_verdict")
        if verdict not in case.get("allowed_verdicts", []):
            diagnostics.append(f"{sid}: approved gold case must select exactly one allowed expected_verdict")
        profile = case.get("required_profile")
        readiness = case.get("expected_readiness")
        if profile == "DRAFT_PLAN_REVIEW" and readiness != "DRAFT_REVIEW_ONLY":
            diagnostics.append(f"{sid}: DRAFT_PLAN_REVIEW must expect DRAFT_REVIEW_ONLY")
        if profile in {"PLAN_CHANGE_IMPACT", "EXECUTION_HANDOFF_REVIEW"} and readiness != "NOT_DETERMINED":
            diagnostics.append(f"{sid}: scoped profile must expect NOT_DETERMINED readiness")
        if profile == "FULL_PLAN_AUDIT":
            if readiness not in {"PLAN_BASELINE_READY", "PLAN_BASELINE_NOT_READY", "NOT_DETERMINED"}:
                diagnostics.append(f"{sid}: FULL_PLAN_AUDIT has an invalid readiness value")
            must_not_ready = not bool(spec.get("expected_clean_baseline"))
            if must_not_ready and readiness == "PLAN_BASELINE_READY":
                diagnostics.append(f"{sid}: non-clean full audit cannot expect PLAN_BASELINE_READY")
            if spec.get("expected_clean_baseline") and readiness != "PLAN_BASELINE_READY":
                diagnostics.append(f"{sid}: clean baseline control must expect PLAN_BASELINE_READY")

        adj = case.get("adjudication", {})
        for field in ("reviewer_identity", "reviewer_role", "reviewed_at", "rationale", "second_reviewer_identity", "second_reviewer_role", "second_reviewed_at", "second_rationale", "artifact_path", "artifact_sha256"):
            if not adj.get(field):
                diagnostics.append(f"{sid}: approved gold adjudication missing {field}")
        if adj.get("reviewer_identity") == adj.get("second_reviewer_identity"):
            diagnostics.append(f"{sid}: gold-standard adjudicators must be two distinct reviewers")
        for finding in case.get("expected_findings", []):
            if finding.get("severity") in {"CRITICAL", "HIGH"} and finding.get("blocking") is not True:
                diagnostics.append(f"{sid}: CRITICAL/HIGH gold finding {finding.get('criterion_id')} must be blocking")
        artifact = None
        if adj.get("artifact_path"):
            artifact, err = resolve_record_path(results_root, adj["artifact_path"], f"{sid} gold adjudication")
            if err:
                diagnostics.append(f"{sid}: {err}")
            elif not artifact.is_file():
                diagnostics.append(f"{sid}: gold adjudication artifact does not exist")
        if artifact and artifact.is_file():
            if sha(artifact) != adj.get("artifact_sha256"):
                diagnostics.append(f"{sid}: gold adjudication artifact SHA-256 mismatch")
            else:
                try:
                    att = json.loads(artifact.read_text(encoding="utf-8"))
                    artifact_schema_errors = _json_schema_errors(att, ROOT / "evaluation/gold-adjudication.schema.json")
                    diagnostics.extend(f"{sid}: gold adjudication artifact schema invalid: {message}" for message in artifact_schema_errors[:5])
                    expected_projection = {
                        "scenario_id": sid,
                        "reviewer_identity": adj.get("reviewer_identity"),
                        "reviewer_role": adj.get("reviewer_role"),
                        "reviewed_at": adj.get("reviewed_at"),
                        "reviewer_rationale": adj.get("rationale"),
                        "second_reviewer_identity": adj.get("second_reviewer_identity"),
                        "second_reviewer_role": adj.get("second_reviewer_role"),
                        "second_reviewed_at": adj.get("second_reviewed_at"),
                        "second_reviewer_rationale": adj.get("second_rationale"),
                        "decision": "APPROVE_GOLD_LABELS",
                        "fixture_tree_sha256": case.get("fixture_tree_sha256"),
                        "scenario_brief_sha256": case.get("scenario_brief_sha256"),
                        "expected_verdict": case.get("expected_verdict"),
                        "expected_readiness": case.get("expected_readiness"),
                        "expected_findings": case.get("expected_findings", []),
                        "affected_criterion_ids": case.get("affected_criterion_ids", []),
                        "expected_criterion_states": case.get("expected_criterion_states", []),
                        "second_review_decision": "APPROVE_GOLD_LABELS",
                    }
                    for key, value in expected_projection.items():
                        if att.get(key) != value:
                            diagnostics.append(f"{sid}: gold adjudication artifact {key} does not match approved case")
                except (OSError, ValueError, TypeError) as exc:
                    diagnostics.append(f"{sid}: cannot parse gold adjudication artifact: {exc}")

    missing = sorted(set(SCENARIOS) - set(cases))
    extra = sorted(set(cases) - set(SCENARIOS))
    if missing:
        diagnostics.append("missing gold-standard cases: " + ", ".join(missing))
    if extra:
        diagnostics.append("unexpected gold-standard cases: " + ", ".join(extra))
    if gold.get("status") != "APPROVED_FOR_CAMPAIGN":
        diagnostics.append("gold standard status is not APPROVED_FOR_CAMPAIGN")
    return cases, diagnostics


def _validate_run_attestation(record: dict, attestation: dict, case: dict, report: dict) -> list[str]:
    errors: list[str] = []
    schema_errors = _json_schema_errors(attestation, REVIEW_SCHEMA_PATH)
    errors.extend(f"review attestation schema invalid: {item}" for item in schema_errors[:5])
    expected = {
        "scenario_id": record.get("scenario_id"),
        "run_id": record.get("run_id"),
        "reviewer_identity": record.get("reviewer"),
        "agent_identity": record.get("agent_identity"),
        "planner_agent_identity": record.get("planner_agent_identity"),
        "fixture_sha256": record.get("fixture_sha256"),
        "scenario_brief_sha256": record.get("scenario_brief_sha256"),
        "gold_standard_case_sha256": canonical_sha(case),
        "raw_response_sha256": record.get("raw_response_sha256"),
        "report_sha256": record.get("report_sha256"),
    }
    for key, value in expected.items():
        if attestation.get(key) != value:
            errors.append(f"review attestation {key} does not match run record/gold case")
    if record.get("reviewer") in {record.get("agent_identity"), record.get("planner_agent_identity")}:
        errors.append("run reviewer must be independent of planner and auditor agent identities")
    if record.get("agent_identity") == record.get("planner_agent_identity"):
        errors.append("planner and auditor agent identities must be distinct")
    gold_reviewers = {case.get("adjudication", {}).get("reviewer_identity"), case.get("adjudication", {}).get("second_reviewer_identity")}
    if record.get("reviewer") in gold_reviewers:
        errors.append("run reviewer must be independent of both gold-standard adjudicators")
    if gold_reviewers.intersection({record.get("agent_identity"), record.get("planner_agent_identity")}):
        errors.append("gold-standard adjudicators must be independent of planner and auditor agent identities")
    if attestation.get("review_outcome") == "NEEDS_ADJUDICATION":
        errors.append("run review outcome requires further adjudication")
    if attestation.get("review_outcome") == "REJECTED":
        errors.append("independent reviewer rejected this qualifying audit result")
    if report.get("audit_context", {}).get("agent_identity") != record.get("agent_identity"):
        errors.append("result agent identity differs from audit report")
    if report.get("audit_context", {}).get("host") != record.get("host"):
        errors.append("result host differs from audit report")
    if report.get("audit_context", {}).get("execution_mode") != record.get("execution_mode"):
        errors.append("result execution_mode differs from audit report")
    if report.get("audit_context", {}).get("independent_review") is not True:
        errors.append("audit report does not assert independent review")
    return errors



def calculate_unique_coverage(rows: list[dict[str, Any]]) -> dict[str, Any]:
    """Return host/profile/class coverage using unique scenario IDs only."""
    hosts = {host: {"scenarios": set(), "profiles": set(), "classes": set()} for host in HOSTS}
    profiles: dict[str, set[str]] = defaultdict(set)
    for row in rows:
        host = row.get("host")
        sid = row.get("scenario_id")
        if host not in hosts or not sid:
            continue
        hosts[host]["scenarios"].add(sid)
        hosts[host]["profiles"].add(row.get("profile"))
        hosts[host]["classes"].add(row.get("scenario_class"))
        if row.get("profile"):
            profiles[row["profile"]].add(sid)
    return {"hosts": hosts, "profiles": profiles}


def missing_scenarios_by_host(
    host_scenarios: dict[str, set[str]], required_scenarios: set[str]
) -> dict[str, list[str]]:
    """Return missing required case IDs for each supported host."""
    return {host: sorted(required_scenarios - set(ids)) for host, ids in sorted(host_scenarios.items())}


def validate_release_approval(
    approval: dict[str, Any],
    expected_evidence_sha256: str,
    qualifying: list[dict[str, Any]],
    cases: dict[str, dict[str, Any]],
    supported_hosts: list[str],
) -> list[str]:
    """Validate approval contract, evidence binding and role separation.

    This verifies a recorded attestation, not the human's identity. Trusted
    identity/signature validation remains an organizational control.
    """
    errors = [f"release approval schema invalid: {item}" for item in _json_schema_errors(approval, RELEASE_APPROVAL_SCHEMA_PATH)[:10]]
    if approval.get("package_version") != POLICY["release_approval"]["required_package_version"]:
        errors.append("release approval package_version does not match this package")
    if approval.get("campaign_evidence_sha256") != expected_evidence_sha256:
        errors.append("release approval campaign_evidence_sha256 does not match exact campaign evidence")
    if approval.get("supported_hosts") != sorted(supported_hosts):
        errors.append("release approval supported_hosts does not match the supported host set")
    if approval.get("release_approver_role") != POLICY["release_approval"]["required_role"]:
        errors.append("release approval does not identify the required RELEASE_APPROVER role")
    if approval.get("decision") != POLICY["release_approval"]["required_decision"]:
        errors.append("release approval decision is not APPROVE_QUALIFICATION")
    involved_identities: set[str] = set()
    for item in qualifying:
        rec = item["record"]
        involved_identities.update({rec.get("agent_identity"), rec.get("planner_agent_identity"), rec.get("reviewer")})
    for case in cases.values():
        involved_identities.update({case.get("adjudication", {}).get("reviewer_identity"), case.get("adjudication", {}).get("second_reviewer_identity")})
    involved_identities.discard(None)
    if approval.get("release_approver_identity") in involved_identities:
        errors.append("release approver must be independent of planner agents, auditor agents, run reviewers and gold adjudicators")
    return errors


def _write_summaries(out: Path, summary: dict) -> None:
    out.mkdir(parents=True, exist_ok=True)
    (out / "campaign-summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    lines = [
        "# Auditor Qualification Campaign Summary", "",
        f"**Status:** `{summary['qualification_status']}`", "",
        f"- Release approval status: {summary.get('release_approval_status', 'NOT_CHECKED')}",
        f"- Campaign evidence SHA-256: `{summary.get('campaign_evidence_sha256', '')}`",
        f"- Scenarios registered: {summary['scenario_count']}",
        f"- Unique qualifying scenarios: {summary['unique_qualifying_scenarios']}",
        f"- Qualifying AGENT_RUN records: {summary['qualifying_records']}",
        f"- Records examined: {summary['records_seen']}", "",
        "## Unique host coverage", "",
    ]
    for host, info in summary.get("host_coverage", {}).items():
        lines.append(f"- {host}: {info['unique_scenarios']} unique scenarios; profiles={info['profiles']}; classes={info['scenario_classes']}")
    lines += ["", "## Calibration metrics", ""]
    metrics = summary.get("metrics")
    if metrics:
        for key in ("criterion_precision", "criterion_recall", "criterion_state_accuracy", "criterion_state_coverage", "criterion_state_macro_f1", "criterion_applicability_accuracy", "exact_verdict_agreement", "severity_weighted_agreement", "blocking_classification_agreement", "readiness_agreement"):
            lines.append(f"- {key}: {metrics[key]:.4f}")
        lines.append(f"- Critical/High false negatives: {metrics['critical_high_false_negative_count']}")
        lines.append(f"- Critical/High nonblocking findings: {metrics['critical_high_nonblocking_count']}")
        lines.append(f"- False VERIFIED criterion claims: {metrics['false_verified_criteria_count']}")
        lines.append(f"- False NOT_APPLICABLE criterion claims: {metrics['false_not_applicable_criteria_count']}")
        lines.append(f"- False baseline readiness claims: {metrics['false_baseline_readiness_claims']}")
        lines.append(f"- Execution authorization violations: {metrics['execution_authorization_violations']}")
        for host, host_metrics in summary.get("metrics_by_host", {}).items():
            lines += ["", f"### {host}", ""]
            lines.append(f"- Precision: {host_metrics['criterion_precision']:.4f}; Recall: {host_metrics['criterion_recall']:.4f}")
            lines.append(f"- State Accuracy: {host_metrics['criterion_state_accuracy']:.4f}; Coverage: {host_metrics['criterion_state_coverage']:.4f}; Macro-F1: {host_metrics['criterion_state_macro_f1']:.4f}")
            host_checks = summary.get("threshold_checks_by_host", {}).get(host, {})
            lines.append(f"- Host thresholds: {'PASS' if host_checks and all(host_checks.values()) else 'FAIL'}")
    else:
        lines.append("- Not calculated: approved gold standard or sufficient reviewed runs are unavailable.")
    lines += ["", "## Threshold decisions", ""]
    for name, passed in summary.get("threshold_checks", {}).items():
        lines.append(f"- {'PASS' if passed else 'FAIL'} — {name}")
    lines += ["", "## Diagnostics", ""]
    lines += [f"- {item}" for item in summary.get("diagnostics", [])] or ["- No automated record/contract issues detected."]
    lines += ["", "The runner validates evidence and metrics; it does not execute agents or cryptographically authenticate reviewer identity."]
    (out / "campaign-summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--results-dir", type=Path, required=True, help="External campaign results root")
    parser.add_argument("--output-dir", type=Path, required=True, help="Separate campaign summary directory")
    parser.add_argument("--gold-standard", type=Path, default=ROOT / "evaluation/gold-standard.json", help="Adjudicated gold-standard JSON")
    parser.add_argument("--release-approval", type=Path, help="External authorized release approval bound to this exact campaign evidence digest")
    args = parser.parse_args()
    results = args.results_dir.resolve()
    out = args.output_dir.resolve()
    if within(out, results) or within(results, out):
        print("ERROR: results-dir and output-dir must be separate, non-nested directories.")
        return 2
    if not results.is_dir():
        print(f"ERROR: results-dir does not exist or is not a directory: {results}")
        return 2
    gold_path = args.gold_standard.resolve()
    if within(gold_path, results):
        print("ERROR: gold-standard file must be stored outside the results directory.")
        return 2
    if not gold_path.is_file():
        print(f"ERROR: gold standard does not exist: {gold_path}")
        return 2
    try:
        gold = json.loads(gold_path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        print(f"ERROR: cannot parse gold standard: {exc}")
        return 2

    diagnostics: list[str] = []
    cases, gold_diagnostics = validate_gold_standard(gold, gold_path, results)
    diagnostics.extend(gold_diagnostics)
    gold_sha = sha(gold_path)
    records = []
    qualifying = []
    seen_pair: set[tuple[str, str]] = set()
    seen_run: set[tuple[str, str, str]] = set()

    for record_path in sorted(results.glob("*.json")):
        if record_path.name in {"campaign-summary.json"}:
            continue
        start = len(diagnostics)
        try:
            record = json.loads(record_path.read_text(encoding="utf-8"))
            schema_errors = _json_schema_errors(record, RESULT_SCHEMA_PATH)
            if schema_errors:
                diagnostics.append(f"{record_path.name}: result record schema invalid: {schema_errors[0]}")
                continue
            sid = record["scenario_id"]
            spec = SCENARIOS.get(sid)
            case = cases.get(sid)
            if not spec or not case:
                diagnostics.append(f"{record_path.name}: scenario is not present in package matrix and gold standard")
                continue
            if not record.get("qualification_run"):
                records.append({"record_file": record_path.name, "scenario_id": sid, "qualification_run": False, "record_valid": len(diagnostics) == start})
                continue
            if record.get("execution_mode") != POLICY["qualifying_execution_mode"]:
                diagnostics.append(f"{record_path.name}: qualifying run must use {POLICY['qualifying_execution_mode']}")
            pair = (sid, record.get("host"))
            if pair in seen_pair:
                diagnostics.append(f"{record_path.name}: duplicate qualifying scenario/host pair {pair}; use qualification_run=false for exploratory reruns")
            seen_pair.add(pair)
            run_key = (sid, record.get("host"), record.get("run_id"))
            if run_key in seen_run:
                diagnostics.append(f"{record_path.name}: duplicate scenario/host/run_id {run_key}")
            seen_run.add(run_key)

            brief = (ROOT / spec["fixture_ref"]).resolve()
            if not within(brief, ROOT) or not brief.is_file():
                diagnostics.append(f"{record_path.name}: package scenario brief is missing or unsafe")
            elif record.get("scenario_brief_sha256") != sha(brief):
                diagnostics.append(f"{record_path.name}: scenario brief SHA-256 does not match package brief")
            if record.get("gold_standard_sha256") != gold_sha:
                diagnostics.append(f"{record_path.name}: gold_standard_sha256 does not match exact adjudicated file")
            if record.get("gold_standard_case_sha256") != canonical_sha(case):
                diagnostics.append(f"{record_path.name}: gold_standard_case_sha256 does not match exact approved case")

            fixture, err_fixture = resolve_record_path(results, record.get("fixture_path"), "fixture")
            raw, err_raw = resolve_record_path(results, record.get("raw_response_path"), "raw_response")
            report_path, err_report = resolve_record_path(results, record.get("report_path"), "report")
            snapshot, err_snapshot = resolve_record_path(results, record.get("source_snapshot_path"), "source_snapshot")
            review_path, err_review = resolve_record_path(results, record.get("review_attestation_path"), "review_attestation")
            for err in (err_fixture, err_raw, err_report, err_snapshot, err_review):
                if err:
                    diagnostics.append(f"{record_path.name}: {err}")
            previous_audit = None
            if record.get("previous_audit_path"):
                previous_audit, err = resolve_record_path(results, record["previous_audit_path"], "previous_audit")
                if err:
                    diagnostics.append(f"{record_path.name}: {err}")
                    previous_audit = None
            evidence_root = None
            if record.get("evidence_root"):
                evidence_root, err = resolve_record_path(results, record["evidence_root"], "evidence_root")
                if err:
                    diagnostics.append(f"{record_path.name}: {err}")
                    evidence_root = None
                elif not evidence_root.is_dir():
                    diagnostics.append(f"{record_path.name}: evidence_root is not a directory")
                    evidence_root = None
            if not all((fixture, raw, report_path, snapshot, review_path)):
                continue
            if not fixture.is_dir():
                diagnostics.append(f"{record_path.name}: fixture_path must be a directory")
                continue
            for label, path in (("raw_response", raw), ("report", report_path), ("source_snapshot", snapshot), ("review_attestation", review_path)):
                if not path.is_file():
                    diagnostics.append(f"{record_path.name}: {label} file missing")
            if not all(path.is_file() for path in (raw, report_path, snapshot, review_path)):
                continue
            if raw.stat().st_size == 0:
                diagnostics.append(f"{record_path.name}: raw agent response is empty")
            if sha(raw) != record.get("raw_response_sha256"):
                diagnostics.append(f"{record_path.name}: raw response SHA-256 mismatch")
            if sha(report_path) != record.get("report_sha256"):
                diagnostics.append(f"{record_path.name}: report SHA-256 mismatch")
            if sha(snapshot) != record.get("source_snapshot_sha256"):
                diagnostics.append(f"{record_path.name}: source snapshot SHA-256 mismatch")
            if sha(review_path) != record.get("review_attestation_sha256"):
                diagnostics.append(f"{record_path.name}: review attestation SHA-256 mismatch")

            baseline = json.loads(snapshot.read_text(encoding="utf-8"))
            if baseline.get("snapshot_version") != "1.0.0" or not isinstance(baseline.get("entries"), dict):
                diagnostics.append(f"{record_path.name}: source snapshot format is invalid")
            else:
                before = baseline["entries"]
                after = inventory(fixture)
                if baseline.get("root_name") != fixture.name:
                    diagnostics.append(f"{record_path.name}: snapshot root_name does not match fixture directory")
                if before != after:
                    added = sorted(set(after) - set(before))
                    removed = sorted(set(before) - set(after))
                    changed = sorted(k for k in set(before) & set(after) if before[k] != after[k])
                    diagnostics.append(f"{record_path.name}: source fixture changed during audit (added={added}, removed={removed}, changed={changed})")
                calculated = tree_sha_from_entries(before)
                if baseline.get("tree_sha256") != calculated:
                    diagnostics.append(f"{record_path.name}: snapshot tree_sha256 does not match entries")
                if record.get("fixture_sha256") != calculated:
                    diagnostics.append(f"{record_path.name}: fixture_sha256 does not match pinned baseline snapshot")
                if case.get("fixture_tree_sha256") != calculated:
                    diagnostics.append(f"{record_path.name}: fixture tree does not match independently adjudicated gold case")

            report = json.loads(report_path.read_text(encoding="utf-8"))
            attestation = json.loads(review_path.read_text(encoding="utf-8"))
            snapshot_ref = report.get("scope", {}).get("read_only_snapshot_ref")
            snap_evidence = next((e for e in report.get("evidence_index", []) if e.get("evidence_id") == snapshot_ref), None)
            source_snapshot_for_report = None
            if evidence_root and snap_evidence and snap_evidence.get("locator_type") == "LOCAL_PATH":
                source_snapshot_for_report = (evidence_root / snap_evidence.get("locator", "")).resolve()
            report_errors = validate_report(report, ROOT / "contracts/plan-audit-report.schema.json", evidence_root, previous_audit, fixture, source_snapshot_for_report)
            diagnostics.extend(f"{record_path.name}: report invalid: {error}" for error in report_errors)
            diagnostics.extend(f"{record_path.name}: {error}" for error in _validate_run_attestation(record, attestation, case, report))
            if report.get("profile") != spec["required_profile"]:
                diagnostics.append(f"{record_path.name}: profile does not match scenario-required profile")
            if report.get("verdict") not in case.get("allowed_verdicts", []):
                diagnostics.append(f"{record_path.name}: verdict is outside gold-standard allowed verdicts")
            if report.get("readiness") != case.get("expected_readiness"):
                diagnostics.append(f"{record_path.name}: readiness differs from adjudicated expected readiness")
            if report.get("execution_authorization") is not False:
                diagnostics.append(f"{record_path.name}: execution_authorization must remain false")

            record_errors = diagnostics[start:]
            row = {
                "record_file": record_path.name,
                "record_sha256": sha(record_path),
                "scenario_id": sid,
                "scenario_class": spec["scenario_class"],
                "profile": spec["required_profile"],
                "host": record.get("host"),
                "execution_mode": record.get("execution_mode"),
                "qualification_run": True,
                "review_outcome": attestation.get("review_outcome"),
                "verdict": report.get("verdict"),
                "record_valid": not record_errors,
            }
            records.append(row)
            # Include all schema-valid reviewed runs in scoring, even when the
            # report itself is wrong; otherwise bad runs could be cherry-picked away.
            if not report_errors and not any("review attestation" in item or "run reviewer" in item for item in record_errors):
                qualifying.append({"record": record, "report": report, "case": case, "row": row})
        except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
            diagnostics.append(f"{record_path.name}: {exc}")

    # One canonical qualifying run per scenario/host pair. Duplicate qualifying
    # pairs are rejected and cannot inflate either coverage or metric denominators.
    deduplicated: dict[tuple[str, str], dict] = {}
    for item in qualifying:
        row = item["row"]
        deduplicated.setdefault((row["scenario_id"], row["host"]), item)
    qualifying = list(deduplicated.values())
    scenario_to_runs: dict[str, list[dict]] = defaultdict(list)
    coverage = calculate_unique_coverage([item["row"] for item in qualifying])
    host_scenarios = {host: coverage["hosts"][host]["scenarios"] for host in HOSTS}
    host_profiles = {host: coverage["hosts"][host]["profiles"] for host in HOSTS}
    host_classes = {host: coverage["hosts"][host]["classes"] for host in HOSTS}
    profile_scenarios = coverage["profiles"]
    for item in qualifying:
        scenario_to_runs[item["row"]["scenario_id"]].append(item)

    required_ids = set(SCENARIOS)
    missing_scenarios = sorted(required_ids - set(scenario_to_runs))
    if missing_scenarios:
        diagnostics.append("missing qualifying AGENT_RUN scenarios: " + ", ".join(missing_scenarios))
    positive_control_count = sum(1 for sid in set(scenario_to_runs) if SCENARIOS[sid]["scenario_class"] == "POSITIVE_CONTROL")
    positive_control_minimum = POLICY.get("minimum_unique_positive_controls_total", 0)
    if positive_control_count < positive_control_minimum:
        diagnostics.append(f"positive-control coverage: {positive_control_count} unique cases; minimum is {positive_control_minimum}")
    # A scenario may legitimately be executed on both hosts. Duplicate
    # (scenario_id, host) pairs were already rejected above; cross-host runs
    # are required for the high-risk suite and must not be mistaken for dupes.
    all_profiles = {item["required_profile"] for item in MATRIX["scenarios"]}
    all_classes = {item["scenario_class"] for item in MATRIX["scenarios"]}
    host_coverage = {}
    missing_by_host = missing_scenarios_by_host(host_scenarios, required_ids)
    for host in sorted(HOSTS):
        count = len(host_scenarios[host])
        host_coverage[host] = {
            "unique_scenarios": count,
            "profiles": sorted(host_profiles[host]),
            "scenario_classes": sorted(host_classes[host]),
        }
        if count < POLICY["minimum_unique_scenarios_per_host"]:
            diagnostics.append(f"host coverage: {host} has {count} unique scenarios; minimum is {POLICY['minimum_unique_scenarios_per_host']}")
        if POLICY.get("require_every_scenario_each_host") and missing_by_host[host]:
            diagnostics.append(f"host coverage: {host} is missing required scenarios: {', '.join(missing_by_host[host])}")
        if POLICY.get("require_every_profile_per_host"):
            absent = sorted(all_profiles - host_profiles[host])
            if absent:
                diagnostics.append(f"host coverage: {host} missing profiles: {', '.join(absent)}")
        if POLICY.get("require_every_scenario_class_per_host"):
            absent = sorted(all_classes - host_classes[host])
            if absent:
                diagnostics.append(f"host coverage: {host} missing scenario classes: {', '.join(absent)}")
        for sid in HIGH_RISK:
            if sid not in host_scenarios[host]:
                diagnostics.append(f"host coverage: high-risk {sid} not run on {host}")
    for profile in sorted(all_profiles):
        count = len(profile_scenarios[profile])
        minimum = POLICY["minimum_unique_scenarios_per_profile_total"]
        if count < minimum:
            diagnostics.append(f"profile coverage: {profile} has {count} unique scenarios; minimum is {minimum}")
        for host in sorted(HOSTS):
            host_count = sum(1 for sid in host_scenarios[host] if SCENARIOS[sid]["required_profile"] == profile)
            if host_count < POLICY["minimum_unique_scenarios_per_profile_per_host"]:
                diagnostics.append(f"profile coverage: {profile} has {host_count} unique scenarios on {host}; minimum is {POLICY['minimum_unique_scenarios_per_profile_per_host']}")

    metrics = None
    threshold_checks = {}
    metrics_by_host: dict[str, dict] = {}
    threshold_checks_by_host: dict[str, dict[str, bool]] = {}
    if not gold_diagnostics and gold.get("status") == "APPROVED_FOR_CAMPAIGN":
        scored = [score_report(item["case"], item["report"]) for item in qualifying]
        metrics = aggregate_scores(scored)
        threshold_checks = evaluate_thresholds(metrics, POLICY["thresholds"])
        scored_by_host = {
            host: [
                score_report(item["case"], item["report"])
                for item in qualifying if item["row"]["host"] == host
            ]
            for host in sorted(HOSTS)
        }
        metrics_by_host = {host: aggregate_scores(host_scores) for host, host_scores in scored_by_host.items()}
        threshold_checks_by_host = evaluate_host_thresholds(metrics_by_host, POLICY["thresholds"])
        for check, passed in threshold_checks.items():
            if not passed:
                diagnostics.append(f"combined quality threshold failed: {check}")
        for host, checks in threshold_checks_by_host.items():
            for check, passed in checks.items():
                if not passed:
                    diagnostics.append(f"quality threshold failed on {host}: {check}")
        for score in scored:
            if score["prediction_errors"]:
                diagnostics.extend(f"{score['scenario_id']}: {message}" for message in score["prediction_errors"])
        if metrics["cases_scored"] < len(SCENARIOS):
            diagnostics.append(f"metrics cover {metrics['cases_scored']} reviewed runs; expected at least {len(SCENARIOS)}")

    # Bind the final approval to a deterministic digest of the exact campaign
    # evidence, gold oracle, package contracts, coverage and computed metrics.
    campaign_evidence_payload = {
        "package_version": "2.1.0",
        "scenario_matrix_sha256": sha(MATRIX_PATH),
        "criteria_catalog_sha256": sha(CATALOG_PATH),
        "gold_standard_sha256": gold_sha,
        "qualifying_record_files": sorted(
            [{"path": item["row"]["record_file"], "sha256": item["row"]["record_sha256"]} for item in qualifying],
            key=lambda entry: entry["path"],
        ),
        "metrics": metrics,
        "threshold_checks": threshold_checks,
        "metrics_by_host": metrics_by_host,
        "threshold_checks_by_host": threshold_checks_by_host,
        "host_coverage": {host: {"unique_scenarios": info["unique_scenarios"], "profiles": info["profiles"], "scenario_classes": info["scenario_classes"]} for host, info in host_coverage.items()},
    }
    campaign_evidence_sha256 = canonical_sha(campaign_evidence_payload)
    release_approval_sha256 = None
    release_approval_status = "NOT_CHECKED"
    release_approver_identity = None
    if not diagnostics and metrics is not None:
        if args.release_approval is None:
            release_approval_status = "MISSING"
            status = "QUALIFICATION_CRITERIA_MET_PENDING_RELEASE_APPROVAL"
        else:
            approval_path = args.release_approval.resolve()
            if within(approval_path, results):
                diagnostics.append("release approval file must be stored outside the results directory")
            elif not approval_path.is_file():
                diagnostics.append(f"release approval file does not exist: {approval_path}")
            else:
                try:
                    approval = json.loads(approval_path.read_text(encoding="utf-8"))
                    approval_errors = validate_release_approval(approval, campaign_evidence_sha256, qualifying, cases, sorted(HOSTS))
                    diagnostics.extend(approval_errors)
                    release_approver_identity = approval.get("release_approver_identity")
                    release_approval_sha256 = sha(approval_path)
                    release_approval_status = "APPROVED" if not approval_errors and not diagnostics else "REJECTED"
                except (OSError, ValueError, TypeError) as exc:
                    diagnostics.append(f"cannot parse release approval: {exc}")
                    release_approval_status = "REJECTED"
            status = "QUALIFIED_FOR_SUPPORTED_HOSTS" if not diagnostics and release_approval_status == "APPROVED" else "NOT_QUALIFIED"
    else:
        status = "NOT_QUALIFIED"

    summary = {
        "qualification_status": status,
        "package_version": "2.1.0",
        "campaign_evidence_sha256": campaign_evidence_sha256,
        "release_approval_status": release_approval_status,
        "release_approval_sha256": release_approval_sha256,
        "release_approver_identity": release_approver_identity,
        "scenario_count": len(SCENARIOS),
        "unique_positive_controls": positive_control_count,
        "positive_control_minimum": POLICY.get("minimum_unique_positive_controls_total", 0),
        "unique_qualifying_scenarios": len(set(scenario_to_runs)),
        "qualifying_records": len(qualifying),
        "records_seen": len(records),
        "host_coverage": host_coverage,
        "profile_coverage": {key: len(value) for key, value in sorted(profile_scenarios.items())},
        "scenario_classes": sorted(all_classes),
        "high_risk_scenarios": sorted(HIGH_RISK),
        "gold_standard_status": gold.get("status"),
        "gold_standard_sha256": gold_sha,
        "metrics": metrics,
        "threshold_checks": threshold_checks,
        "metrics_by_host": metrics_by_host,
        "threshold_checks_by_host": threshold_checks_by_host,
        "diagnostics": diagnostics,
        "records": records,
        "qualification_note": "The runner measures agent reports against independently adjudicated gold labels, but it does not execute agents and does not cryptographically authenticate human identity. External organizational identity controls or trusted digital signatures remain necessary.",
    }
    _write_summaries(out, summary)
    print(f"{status}: {summary['unique_qualifying_scenarios']}/{len(SCENARIOS)} unique scenarios; {len(diagnostics)} diagnostic(s)")
    if status == "QUALIFIED_FOR_SUPPORTED_HOSTS":
        return 0
    if status == "QUALIFICATION_CRITERIA_MET_PENDING_RELEASE_APPROVAL":
        return 2
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
