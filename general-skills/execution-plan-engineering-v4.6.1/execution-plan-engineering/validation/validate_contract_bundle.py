#!/usr/bin/env python3
"""Fail-closed semantic validator for Execution Plan Manifest 2.1.0 / TCA contracts.

The validator proves structure and reference consistency only. It cannot prove that
human-authored evidence is truthful, that a risk score reflects reality, or that a
planner/agent behaved correctly; those require independent review and qualification.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import sys
from collections import defaultdict
from datetime import datetime
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

try:
    from jsonschema import Draft202012Validator, FormatChecker
except ImportError:
    print("ERROR: install requirements.txt (jsonschema>=4.18,<5)", file=sys.stderr)
    raise SystemExit(2)

SCHEMA_DIR = Path(__file__).resolve().parents[1] / "contracts" / "schemas"
SCHEMAS = {
    "plan": "plan-manifest.schema.json",
    "wp": "work-package.schema.json",
    "ec": "execution-contract.schema.json",
    "vc": "verification-contract.schema.json",
    "er": "execution-record.schema.json",
    "vr": "verification-record.schema.json",
    "cd": "completion-decision.schema.json",
}
WEIGHTS = {
    "impact": 3,
    "reversibility": 3,
    "data_sensitivity": 3,
    "scope": 2,
    "uncertainty": 2,
    "concurrency_external_effects": 2,
}
HARD_FACTORS = ("impact", "reversibility", "data_sensitivity", "concurrency_external_effects")
TRIGGERS = {
    "production_data_deletion",
    "real_financial_posting_or_movement",
    "production_credentials_or_privilege_changes",
    "irreversible_external_transaction",
}
LEVEL_RANK = {"UNKNOWN": 0, "LOW": 1, "MEDIUM": 2, "HIGH": 3, "CRITICAL": 4}


def load_json(path: Path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        raise ValueError(f"Cannot read JSON {path}: {exc}") from exc


def validate_schema(doc, key, label, errors):
    latest = load_json(SCHEMA_DIR / SCHEMAS[key])
    latest_version = latest.get("$id", "").rsplit(":", 1)[-1]
    supplied_version = str(doc.get("schema_version", latest_version))
    if supplied_version != latest_version:
        legacy_name = SCHEMAS[key].replace(".schema.json", f"-{supplied_version}.schema.json")
        legacy_path = SCHEMA_DIR / "legacy" / legacy_name
        if legacy_path.is_file():
            schema = load_json(legacy_path)
        else:
            errors.append(f"{label}: unsupported {key} schema_version {supplied_version}; expected {latest_version} or a registered legacy schema")
            return
    else:
        schema = latest
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    for err in sorted(validator.iter_errors(doc), key=lambda e: list(map(str, e.absolute_path))):
        loc = "/" + "/".join(map(str, err.absolute_path))
        errors.append(f"{label}{loc}: {err.message}")


def safe_resolve(root: Path, relative: str) -> Path:
    candidate = Path(relative)
    if candidate.is_absolute() or ".." in candidate.parts or "\\" in relative:
        raise ValueError(f"unsafe relative path: {relative}")
    base = root.resolve()
    resolved = (root / candidate).resolve()
    if resolved != base and base not in resolved.parents:
        raise ValueError(f"path escapes bundle root: {relative}")
    if not resolved.is_file():
        raise ValueError(f"referenced file does not exist: {relative}")
    return resolved


def parse_time(value):
    if not value:
        return None
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
        if parsed.tzinfo is None:
            return None
        return parsed
    except (TypeError, ValueError):
        return None


def exact_ref(ref, kind, doc):
    """Compare full immutable identity, not just the reusable ID."""
    if not isinstance(ref, dict) or not isinstance(doc, dict):
        return False
    expected = {
        "contract_type": kind,
        "id": doc.get({"WORK_PACKAGE": "work_package_id", "EXECUTION": "execution_contract_id", "VERIFICATION": "verification_contract_id"}.get(kind, "")),
        "contract_revision": doc.get("contract_revision"),
        "schema_version": doc.get("schema_version"),
    }
    return all(ref.get(k) == v for k, v in expected.items())


def score_risk(risk, label, errors):
    rid = risk.get("risk_id", "<unknown>")
    status = risk.get("assessment_status")
    level = risk.get("level")
    if status == "UNASSESSED":
        if level != "UNKNOWN":
            errors.append(f"risk {rid}: UNASSESSED risk must have level UNKNOWN")
        if risk.get("score") is not None:
            errors.append(f"risk {rid}: UNASSESSED risk must not carry a numeric score")
        if risk.get("hard_escalation_triggers") is not None:
            errors.append(f"risk {rid}: UNASSESSED risk must use null hard_escalation_triggers")
        if not risk.get("limitations"):
            errors.append(f"risk {rid}: UNASSESSED risk must document limitations")
        return
    if status != "ASSESSED":
        errors.append(f"risk {rid}: unsupported assessment_status {status!r}")
        return

    factors = risk.get("factors")
    if not isinstance(factors, dict) or any(not isinstance(factors.get(k), int) or not 1 <= factors[k] <= 5 for k in WEIGHTS):
        errors.append(f"risk {rid}: ASSESSED risk requires all six integer factors in range 1..5")
        return
    if risk.get("hard_escalation_triggers") is None:
        errors.append(f"risk {rid}: assessed risk must declare hard_escalation_triggers (use [] when none apply)")
        triggers = set()
    else:
        triggers = set(risk.get("hard_escalation_triggers", []))
        unknown = triggers - TRIGGERS
        if unknown:
            errors.append(f"risk {rid}: unknown hard escalation trigger(s): {sorted(unknown)}")

    numerator = sum(Decimal(WEIGHTS[k]) * Decimal(factors[k]) for k in WEIGHTS)
    denominator = Decimal(sum(WEIGHTS.values()))
    calculated = (numerator / denominator).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    supplied = risk.get("score")
    try:
        supplied_decimal = Decimal(str(supplied)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
        if supplied_decimal != calculated:
            errors.append(f"risk {rid}: supplied score {supplied} does not match calculated score {calculated}")
    except Exception:
        errors.append(f"risk {rid}: assessed risk requires a numeric score")

    if calculated <= Decimal("1.79"):
        minimum = "LOW"
    elif calculated <= Decimal("2.59"):
        minimum = "MEDIUM"
    elif calculated <= Decimal("3.59"):
        minimum = "HIGH"
    else:
        minimum = "CRITICAL"
    if triggers or any(factors[k] == 5 for k in HARD_FACTORS):
        minimum = "CRITICAL"
    elif any(factors[k] == 4 for k in HARD_FACTORS) and LEVEL_RANK[minimum] < LEVEL_RANK["HIGH"]:
        minimum = "HIGH"

    actual = risk.get("level")
    if actual not in LEVEL_RANK:
        errors.append(f"risk {rid}: invalid level {actual!r}")
        return
    if LEVEL_RANK[actual] < LEVEL_RANK[minimum]:
        errors.append(f"risk {rid}: level {actual} is below mandatory minimum {minimum}")
    if LEVEL_RANK[actual] > LEVEL_RANK[minimum] and not risk.get("manual_escalation_rationale"):
        errors.append(f"risk {rid}: upward manual escalation requires manual_escalation_rationale")

    for field in ("owner", "reviewer", "reviewed_at"):
        if not risk.get(field):
            errors.append(f"risk {rid}: assessed risk requires {field}")
    if not parse_time(risk.get("reviewed_at")):
        errors.append(f"risk {rid}: reviewed_at must be a timezone-aware date-time")
    if not risk.get("evidence_refs"):
        errors.append(f"risk {rid}: assessed risk requires evidence_refs")
    if actual in ("HIGH", "CRITICAL"):
        for field in ("recovery_owner", "response_plan"):
            if not risk.get(field):
                errors.append(f"risk {rid}: {actual} risk requires {field}")
        if risk.get("independent_review_required") is not True:
            errors.append(f"risk {rid}: {actual} risk requires independent_review_required=true")
        if not risk.get("recovery_evidence_refs"):
            errors.append(f"risk {rid}: {actual} risk requires recovery_evidence_refs")
    if actual == "CRITICAL":
        for field in ("scoped_authorization_ref", "controlled_execution_window", "post_action_verification"):
            if not risk.get(field):
                errors.append(f"risk {rid}: CRITICAL risk requires {field}")
        if not risk.get("stop_criteria"):
            errors.append(f"risk {rid}: CRITICAL risk requires stop_criteria")


def validate_bundle(manifest_path: Path, require_baseline=False, evidence_root=None):
    errors, warnings = [], []
    manifest_path = manifest_path.resolve()
    bundle_root = manifest_path.parent
    try:
        plan = load_json(manifest_path)
    except ValueError as exc:
        return [str(exc)], warnings, None

    validate_schema(plan, "plan", str(manifest_path), errors)
    if errors:
        return errors, warnings, plan

    # Source and requirement identity.
    source_ids = [x["source_id"] for x in plan["sources"]]
    if len(source_ids) != len(set(source_ids)):
        errors.append("duplicate source_id")
    source_set = set(source_ids)
    req_list = plan["requirements"]
    req_by_id = {x["requirement_id"]: x for x in req_list}
    if len(req_by_id) != len(req_list):
        errors.append("duplicate requirement_id")
    for req in req_list:
        for source_id in req["source_refs"]:
            if source_id not in source_set:
                errors.append(f"requirement {req['requirement_id']} references missing source {source_id}")
    for collection, id_field in (("decisions", "decision_id"), ("assumptions", "assumption_id"), ("open_questions", "question_id"), ("change_log", "change_id")):
        ids = [x.get(id_field) for x in plan.get(collection, [])]
        if len(ids) != len(set(ids)):
            errors.append(f"duplicate {id_field} in {collection}")
    decision_ids = {x.get("decision_id") for x in plan.get("decisions", [])}
    for wp_entry in plan.get("work_packages", []):
        pass
    for question in plan.get("open_questions", []):
        if question.get("status") == "RESOLVED" and not (question.get("resolution") and question.get("resolved_by") and parse_time(question.get("resolved_at"))):
            errors.append(f"resolved question {question.get('question_id')} requires resolution, resolved_by and timezone-aware resolved_at")
        if question.get("status") == "DEFERRED" and not question.get("decision_ref"):
            errors.append(f"deferred question {question.get('question_id')} requires decision_ref")
    for assumption in plan.get("assumptions", []):
        if assumption.get("status") == "CONFIRMED" and not assumption.get("evidence_refs"):
            errors.append(f"confirmed assumption {assumption.get('assumption_id')} requires evidence_refs")
        if assumption.get("status") == "REJECTED" and not assumption.get("resolution"):
            errors.append(f"rejected assumption {assumption.get('assumption_id')} requires resolution")

    # Read active and archived contracts into a revision-aware immutable catalog.
    contract_docs = {"WORK_PACKAGE": {}, "EXECUTION": {}, "VERIFICATION": {}}
    contract_meta = {"WORK_PACKAGE": {}, "EXECUTION": {}, "VERIFICATION": {}}
    contract_catalog = {}
    contract_id_fields = {"WORK_PACKAGE": "work_package_id", "EXECUTION": "execution_contract_id", "VERIFICATION": "verification_contract_id"}
    def catalog_key(kind, doc):
        return (kind, doc.get(contract_id_fields[kind]), doc.get("contract_revision"), doc.get("schema_version"))
    entry_specs = [
        ("work_packages", "WORK_PACKAGE", "wp", "work_package_id"),
        ("execution_contracts", "EXECUTION", "ec", "execution_contract_id"),
        ("verification_contracts", "VERIFICATION", "vc", "verification_contract_id"),
    ]
    for collection, kind, schema_key, id_field in entry_specs:
        seen = set()
        for entry in plan[collection]:
            entity_id = entry[id_field]
            if entity_id in seen:
                errors.append(f"duplicate {id_field} in manifest: {entity_id}")
            seen.add(entity_id)
            cref = entry["contract_ref"]
            try:
                path = safe_resolve(bundle_root, cref["path"])
                doc = load_json(path)
            except ValueError as exc:
                errors.append(str(exc))
                continue
            validate_schema(doc, schema_key, str(path), errors)
            if doc.get(id_field) != entity_id:
                errors.append(f"manifest {id_field} does not match file {path}")
            if doc.get("contract_revision") != cref.get("revision") or doc.get("schema_version") != cref.get("schema_version"):
                errors.append(f"contract reference revision/schema mismatch: {path}")
            expected_type = kind
            if doc.get("contract_type") != expected_type:
                errors.append(f"wrong contract_type in {path}: expected {expected_type}")
            if require_baseline and doc.get("contract_status") != "APPROVED":
                errors.append(f"baseline requires APPROVED contract status; found {doc.get('contract_status')} in {path}")
            contract_docs[kind][entity_id] = doc
            contract_meta[kind][entity_id] = {"path": cref["path"], "revision": cref["revision"], "schema_version": cref["schema_version"]}
            key = catalog_key(kind, doc)
            if key in contract_catalog:
                errors.append(f"duplicate active contract revision identity: {key}")
            contract_catalog[key] = doc

            if kind == "EXECUTION":
                if doc.get("schema_version") == "1.1.0":
                    allowed = doc.get("allowed_actions", [])
                    action_ids = [x.get("action_id") for x in allowed]
                    if len(action_ids) != len(set(action_ids)):
                        errors.append(f"Execution Contract {entity_id} has duplicate allowed action_id")
                    action_by_id = {x.get("action_id"): x for x in allowed}
                    prohibited_ids = [x.get("action_id") for x in doc.get("prohibited_actions", [])]
                    if len(prohibited_ids) != len(set(prohibited_ids)):
                        errors.append(f"Execution Contract {entity_id} has duplicate prohibited action_id")
                    overlap_ids = set(action_ids) & set(prohibited_ids)
                    if overlap_ids:
                        errors.append(f"Execution Contract {entity_id} both allows and prohibits action IDs: {sorted(overlap_ids)}")
                    gates = doc.get("approval_gates", [])
                    gate_ids = [x.get("gate_id") for x in gates]
                    gate_actions = [x.get("action_id") for x in gates]
                    if len(gate_ids) != len(set(gate_ids)):
                        errors.append(f"Execution Contract {entity_id} has duplicate approval gate_id")
                    if len(gate_actions) != len(set(gate_actions)):
                        errors.append(f"Execution Contract {entity_id} has multiple approval gates for one action_id")
                    for gate in gates:
                        action = action_by_id.get(gate.get("action_id"))
                        if action is None or action.get("approval_required") is not True:
                            errors.append(f"Execution Contract {entity_id} approval gate {gate.get('gate_id')} must reference an existing approval_required action_id")
                    for action in allowed:
                        if action.get("approval_required") is True and action.get("action_id") not in gate_actions:
                            errors.append(f"Execution Contract {entity_id} approval-required action {action.get('action_id')} has no approval gate")
                    from path_policy import validate_pattern
                    for pattern in doc.get("write_scope", {}).get("allow", []) + doc.get("write_scope", {}).get("deny", []):
                        try: validate_pattern(pattern)
                        except ValueError as exc: errors.append(f"Execution Contract {entity_id} invalid path pattern {pattern!r}: {exc}")
                    for resource in doc.get("protected_resources", []):
                        for pattern in resource.get("path_patterns", []):
                            try: validate_pattern(pattern)
                            except ValueError as exc: errors.append(f"Execution Contract {entity_id} protected resource {resource.get('resource_id')} has invalid path pattern {pattern!r}: {exc}")
                else:
                    overlap = set(doc.get("allowed_actions", [])) & set(doc.get("prohibited_actions", []))
                    if overlap:
                        errors.append(f"Execution Contract {entity_id} both allows and prohibits: {sorted(overlap)}")
                sequences = [x.get("sequence") for x in doc.get("execution_steps", [])]
                if len(sequences) != len(set(sequences)):
                    errors.append(f"Execution Contract {entity_id} has duplicate step sequence numbers")
                write_scope = doc.get("write_scope", {})
                if write_scope.get("mode") == "ALLOW_LIST" and not write_scope.get("allow"):
                    errors.append(f"Execution Contract {entity_id} uses ALLOW_LIST with an empty allow list")

    # Archived contract revisions are immutable and may be referenced by historical records.
    for archived in plan.get("contract_history", []):
        kind = archived.get("contract_type")
        if kind not in contract_docs:
            errors.append(f"contract_history has unsupported contract_type {kind!r}")
            continue
        try:
            archived_path = safe_resolve(bundle_root, archived["path"])
            archived_doc = load_json(archived_path)
        except (ValueError, KeyError) as exc:
            errors.append(f"contract_history {archived.get('contract_id')}: {exc}")
            continue
        schema_key = {"WORK_PACKAGE": "wp", "EXECUTION": "ec", "VERIFICATION": "vc"}[kind]
        validate_schema(archived_doc, schema_key, str(archived_path), errors)
        identity = catalog_key(kind, archived_doc)
        expected_identity = (kind, archived.get("contract_id"), archived.get("contract_revision"), archived.get("schema_version"))
        if identity != expected_identity:
            errors.append(f"archived contract identity mismatch at {archived_path}: expected {expected_identity}, found {identity}")
        if archived_doc.get("contract_status") == "APPROVED" and archived.get("record_status") not in ("SUPERSEDED", "RETIRED"):
            errors.append(f"archived contract {identity} must be marked SUPERSEDED or RETIRED")
        if archived.get("superseded_by_revision") is not None and archived.get("superseded_by_revision") <= archived.get("contract_revision", 0):
            errors.append(f"archived contract {identity} superseded_by_revision must be greater than its revision")
        try:
            digest = hashlib.sha256(archived_path.read_bytes()).hexdigest()
            if archived.get("content_sha256") and digest.lower() != archived["content_sha256"].lower():
                errors.append(f"archived contract {identity} content hash mismatch")
        except OSError as exc:
            errors.append(f"cannot hash archived contract {identity}: {exc}")
        if identity in contract_catalog:
            errors.append(f"duplicate contract revision identity across active/history: {identity}")
        else:
            contract_catalog[identity] = archived_doc

    def resolve_contract_ref(ref, kind):
        if not isinstance(ref, dict):
            return None
        key = (kind, ref.get("id"), ref.get("contract_revision"), ref.get("schema_version"))
        return contract_catalog.get(key)

    wp_docs = contract_docs["WORK_PACKAGE"]
    ec_docs = contract_docs["EXECUTION"]
    vc_docs = contract_docs["VERIFICATION"]
    wp_entries = {x["work_package_id"]: x for x in plan["work_packages"]}
    ec_by_wp, vc_by_wp = defaultdict(list), defaultdict(list)

    # Requirement-to-work and work-to-requirement coverage.
    requirement_wp_coverage = defaultdict(set)
    requirement_criterion_coverage = defaultdict(set)
    risk_ids = {x.get("risk_id") for x in plan["risks"]}
    for wp_id, wp in wp_docs.items():
        req_refs = wp.get("requirement_refs", [])
        req_ids = set()
        for ref in req_refs:
            rid = ref["id"]
            req_ids.add(rid)
            req = req_by_id.get(rid)
            if req is None:
                errors.append(f"WorkPackage {wp_id} references missing requirement {rid}")
            else:
                if ref["revision"] != req["revision"]:
                    errors.append(f"WorkPackage {wp_id} pins wrong requirement revision {rid}")
                if str(req.get("status", "")).upper() != "IN_SCOPE":
                    errors.append(f"WorkPackage {wp_id} references requirement {rid} that is not IN_SCOPE")
                requirement_wp_coverage[rid].add(wp_id)
        purpose = wp.get("work_purpose")
        if purpose == "DELIVERY" and not req_ids:
            errors.append(f"WorkPackage {wp_id}: DELIVERY work must reference at least one requirement")
        if purpose == "ENABLER" and not req_ids and not wp.get("enabler_rationale"):
            errors.append(f"WorkPackage {wp_id}: unlinked ENABLER requires enabler_rationale")
        if purpose == "ENABLER" and not req_ids:
            warnings.append(f"WorkPackage {wp_id} is a rationale-based ENABLER with no direct requirement reference")

        criteria = wp.get("acceptance_criteria", [])
        criterion_ids = [c["criterion_id"] for c in criteria]
        if len(criterion_ids) != len(set(criterion_ids)):
            errors.append(f"WorkPackage {wp_id} has duplicate acceptance criterion IDs")
        criterion_req_covered = set()
        for criterion in criteria:
            for rid in criterion.get("requirement_refs", []):
                if rid not in req_ids:
                    errors.append(f"WorkPackage {wp_id} criterion {criterion['criterion_id']} references requirement {rid} not referenced by the WorkPackage")
                criterion_req_covered.add(rid)
                requirement_criterion_coverage[rid].add(criterion["criterion_id"])
        for criterion in criteria:
            testability = criterion.get("testability")
            cid = criterion.get("criterion_id")
            if not isinstance(testability, dict):
                errors.append(f"WorkPackage {wp_id} criterion {cid} requires a testability object")
                continue
            for field in ("observable_condition", "pass_condition"):
                value = str(testability.get(field, "")).strip()
                if len(value) < 12 or value.upper() in ("TBD", "TBC", "N/A", "NOT_SPECIFIED") or "MIGRATION_REQUIRES_HUMAN_REFINEMENT" in value:
                    errors.append(f"WorkPackage {wp_id} criterion {cid} has non-operational testability.{field}")
            if testability.get("classification") == "QUANTITATIVE":
                measurement = testability.get("measurement")
                if not isinstance(measurement, dict):
                    errors.append(f"WorkPackage {wp_id} criterion {cid} is QUANTITATIVE but has no measurement definition")
                elif measurement.get("operator") == "BETWEEN" and "upper_bound" not in measurement:
                    errors.append(f"WorkPackage {wp_id} criterion {cid} BETWEEN measurement requires upper_bound")
            if testability.get("classification") == "REVIEWABLE" and testability.get("verification_method") != "REVIEW":
                warnings.append(f"WorkPackage {wp_id} criterion {cid} is REVIEWABLE; ensure a named reviewer and rubric are specified")
        duration = wp.get("duration_estimate")
        if not isinstance(duration, dict):
            errors.append(f"WorkPackage {wp_id} requires an explicit duration_estimate disposition")
        elif duration.get("status") == "ESTIMATED":
            vals = [duration.get("minimum"), duration.get("likely"), duration.get("maximum")]
            if any(not isinstance(v, (int, float)) for v in vals) or not (0 <= vals[0] <= vals[1] <= vals[2]):
                errors.append(f"WorkPackage {wp_id} duration_estimate must satisfy 0 <= minimum <= likely <= maximum")
            if not duration.get("unit") or not duration.get("confidence"):
                errors.append(f"WorkPackage {wp_id} estimated duration requires unit and confidence")
        elif duration and duration.get("status") == "NOT_APPLICABLE" and not duration.get("rationale"):
            errors.append(f"WorkPackage {wp_id} NOT_APPLICABLE duration requires rationale")
        elif require_baseline and duration and duration.get("status") == "NOT_ESTIMATED":
            errors.append(f"WorkPackage {wp_id} cannot baseline with NOT_ESTIMATED duration")

        resource_assessment = wp.get("resource_assessment")
        if not isinstance(resource_assessment, dict):
            errors.append(f"WorkPackage {wp_id} requires an explicit resource_assessment disposition")
        else:
            if not resource_assessment.get("assessed_by") or not parse_time(resource_assessment.get("assessed_at")):
                errors.append(f"WorkPackage {wp_id} resource_assessment requires an owner and timezone-aware assessed_at")
            if resource_assessment.get("status") == "ESTIMATED" and not wp.get("resource_estimates"):
                errors.append(f"WorkPackage {wp_id} resource_assessment is ESTIMATED but resource_estimates is empty")
            if resource_assessment.get("status") == "NOT_REQUIRED" and wp.get("resource_estimates"):
                errors.append(f"WorkPackage {wp_id} resource_assessment is NOT_REQUIRED but resource estimates exist")
            if require_baseline and resource_assessment.get("status") == "NOT_ASSESSED":
                errors.append(f"WorkPackage {wp_id} cannot baseline with NOT_ASSESSED resource demand")
        for resource in wp.get("resource_estimates", []):
            if resource.get("effort_hours_max", 0) < resource.get("effort_hours_min", 0):
                errors.append(f"WorkPackage {wp_id} resource estimate has maximum effort below minimum")

        for rid in req_ids:
            if rid not in criterion_req_covered:
                errors.append(f"WorkPackage {wp_id} has no acceptance criterion mapped to requirement {rid}")
        for risk_ref in wp.get("risk_refs", []):
            if risk_ref not in risk_ids:
                errors.append(f"WorkPackage {wp_id} references unknown risk {risk_ref}")

    for req in req_list:
        rid = req["requirement_id"]
        if str(req.get("status", "")).upper() == "IN_SCOPE":
            if not requirement_wp_coverage.get(rid):
                errors.append(f"IN_SCOPE requirement {rid} is not covered by any WorkPackage")
            if not requirement_criterion_coverage.get(rid):
                errors.append(f"IN_SCOPE requirement {rid} is not covered by any acceptance criterion")

    # Cross-contract work package pins and criterion coverage across multiple VCs.
    for entry in plan["execution_contracts"]:
        wp_id = entry["work_package_id"]
        doc = ec_docs.get(entry["execution_contract_id"])
        if wp_id not in wp_docs:
            errors.append(f"execution contract references absent WorkPackage {wp_id}")
            continue
        if doc is None:
            continue
        if not exact_ref(doc.get("work_package_ref"), "WORK_PACKAGE", wp_docs[wp_id]):
            errors.append(f"Execution Contract {doc['execution_contract_id']} is not pinned to the exact WorkPackage revision/schema")
        ec_by_wp[wp_id].append(doc)
    for entry in plan["verification_contracts"]:
        wp_id = entry["work_package_id"]
        doc = vc_docs.get(entry["verification_contract_id"])
        if wp_id not in wp_docs:
            errors.append(f"verification contract references absent WorkPackage {wp_id}")
            continue
        if doc is None:
            continue
        if not exact_ref(doc.get("work_package_ref"), "WORK_PACKAGE", wp_docs[wp_id]):
            errors.append(f"Verification Contract {doc['verification_contract_id']} is not pinned to the exact WorkPackage revision/schema")
        vc_by_wp[wp_id].append(doc)

    for wp_id, wp in wp_docs.items():
        all_criteria = {c["criterion_id"] for c in wp.get("acceptance_criteria", [])}
        all_covered = set()
        for vc in vc_by_wp[wp_id]:
            covered_ids = [x["criterion_id"] for x in vc.get("criterion_coverage", [])]
            if len(covered_ids) != len(set(covered_ids)):
                errors.append(f"Verification Contract {vc['verification_contract_id']} has duplicate criterion coverage")
            all_covered.update(covered_ids)
            method_ids = {x["method_id"] for x in vc.get("verification_methods", [])}
            evidence_req_ids = {x["evidence_id"] for x in vc.get("evidence_requirements", [])}
            for item in vc.get("criterion_coverage", []):
                for mid in item.get("verification_method_refs", []):
                    if mid not in method_ids:
                        errors.append(f"Verification Contract {vc['verification_contract_id']} references missing method {mid}")
                for evid in item.get("required_evidence_refs", []):
                    if evid not in evidence_req_ids:
                        errors.append(f"Verification Contract {vc['verification_contract_id']} references missing evidence requirement {evid}")
                if item.get("criterion_id") not in all_criteria:
                    errors.append(f"Verification Contract {vc['verification_contract_id']} references unknown criterion {item.get('criterion_id')}")
        missing = all_criteria - all_covered
        if missing:
            errors.append(f"WorkPackage {wp_id} has acceptance criteria not covered by any Verification Contract: {sorted(missing)}")
        if require_baseline:
            if not ec_by_wp[wp_id]:
                errors.append(f"WorkPackage {wp_id} requires at least one approved Execution Contract")
            if not vc_by_wp[wp_id]:
                errors.append(f"WorkPackage {wp_id} requires at least one approved Verification Contract")
            if any(x.get("contract_status") != "APPROVED" for x in ec_by_wp[wp_id] + vc_by_wp[wp_id]):
                errors.append(f"WorkPackage {wp_id} has a non-APPROVED dependent contract at baseline")

    # Dependency DAG and revision pinning.
    graph = {wp_id: [] for wp_id in wp_docs}
    for wp_id, wp in wp_docs.items():
        for dep in wp.get("dependency_refs", []):
            dep_id = dep["id"]
            if dep_id not in wp_docs:
                errors.append(f"WorkPackage {wp_id} has missing dependency {dep_id}")
            else:
                if dep["revision"] != wp_docs[dep_id].get("contract_revision"):
                    errors.append(f"WorkPackage {wp_id} pins wrong dependency revision {dep_id}")
                if dep_id == wp_id:
                    errors.append(f"WorkPackage {wp_id} cannot depend on itself")
                graph[wp_id].append(dep_id)
    visiting, visited = set(), set()
    def visit(node):
        if node in visiting:
            errors.append(f"dependency cycle detected at {node}")
            return
        if node in visited:
            return
        visiting.add(node)
        for parent in graph.get(node, []):
            visit(parent)
        visiting.remove(node)
        visited.add(node)
    for node in graph:
        visit(node)

    # Phase and wave bidirectional membership and dependency-consistent order.
    phase_ids = [p["phase_id"] for p in plan["phases"]]
    if len(phase_ids) != len(set(phase_ids)):
        errors.append("duplicate phase_id")
    phase_membership = defaultdict(list)
    for phase in plan["phases"]:
        for wid in phase["work_package_ids"]:
            phase_membership[wid].append(phase["phase_id"])
            if wid not in wp_docs:
                errors.append(f"phase {phase['phase_id']} references missing WorkPackage {wid}")
    for wp_id, entry in wp_entries.items():
        phase_id = entry["phase_id"]
        if phase_id not in phase_ids:
            errors.append(f"WorkPackage {wp_id} references missing phase {phase_id}")
        if phase_membership.get(wp_id, []) != [phase_id]:
            errors.append(f"WorkPackage {wp_id} must appear exactly once in its declared phase")

    wave_ids = [w["wave_id"] for w in plan["schedule_waves"]]
    wave_sequences = [w["sequence"] for w in plan["schedule_waves"]]
    if len(wave_ids) != len(set(wave_ids)):
        errors.append("duplicate wave_id")
    if len(wave_sequences) != len(set(wave_sequences)):
        errors.append("schedule wave sequence values must be unique")
    wave_map = {w["wave_id"]: w for w in plan["schedule_waves"]}
    wp_to_wave = {}
    for wave in plan["schedule_waves"]:
        members = wave["work_package_ids"]
        if wave["parallelism_class"] == "SEQUENTIAL" and len(members) > 1:
            errors.append(f"SEQUENTIAL wave {wave['wave_id']} must contain one WorkPackage; split ordered tasks into distinct waves")
        if wave["parallelism_class"] == "PARALLEL_CONDITIONAL" and len(members) > 1 and not wave["conditions"]:
            errors.append(f"PARALLEL_CONDITIONAL wave {wave['wave_id']} requires explicit conditions")
        for wid in members:
            if wid not in wp_docs:
                errors.append(f"wave {wave['wave_id']} references missing WorkPackage {wid}")
            if wid in wp_to_wave:
                errors.append(f"WorkPackage {wid} is assigned to multiple schedule waves")
            wp_to_wave[wid] = wave
    for wp_id, entry in wp_entries.items():
        declared_wave = entry.get("schedule_wave_id")
        if declared_wave:
            if declared_wave not in wave_map:
                errors.append(f"WorkPackage {wp_id} references missing wave {declared_wave}")
            elif wp_id not in wave_map[declared_wave]["work_package_ids"]:
                errors.append(f"WorkPackage {wp_id} missing from its wave membership list")
            elif wp_to_wave.get(wp_id, {}).get("wave_id") != declared_wave:
                errors.append(f"WorkPackage {wp_id} schedule_wave_id disagrees with wave membership")
        elif require_baseline:
            errors.append(f"WorkPackage {wp_id} must declare schedule_wave_id at baseline")
    if require_baseline and set(wp_to_wave) != set(wp_docs):
        errors.append("every WorkPackage must be assigned to exactly one schedule wave at baseline")

    for wp_id, dependencies in graph.items():
        current_wave = wp_to_wave.get(wp_id)
        for dep_id in dependencies:
            prereq_wave = wp_to_wave.get(dep_id)
            if current_wave and prereq_wave:
                if prereq_wave["sequence"] >= current_wave["sequence"]:
                    errors.append(f"dependency order violation: prerequisite {dep_id} must be in an earlier wave than {wp_id}")
                if prereq_wave["wave_id"] == current_wave["wave_id"]:
                    errors.append(f"dependent WorkPackages {dep_id} and {wp_id} cannot share the same schedule wave")

    # Evidence registry, path containment, and traceability.
    evidence_root = (evidence_root or bundle_root).resolve()
    evidence_list = plan["evidence_registry"]
    evidence_by_id = {x["evidence_id"]: x for x in evidence_list}
    if len(evidence_by_id) != len(evidence_list):
        errors.append("duplicate evidence_id")
    all_criteria_ids = {c["criterion_id"] for wp in wp_docs.values() for c in wp.get("acceptance_criteria", [])}
    for ev in evidence_list:
        if ev["status"] == "CURRENT" and ev["evidence_type"] in ("FILE", "COMMAND_OUTPUT", "TEST_REPORT"):
            try:
                evidence_path = safe_resolve(evidence_root, ev["locator"])
                supplied_hash = ev.get("sha256")
                if not supplied_hash:
                    errors.append(f"evidence {ev['evidence_id']}: CURRENT file evidence requires sha256")
                else:
                    actual_hash = hashlib.sha256(evidence_path.read_bytes()).hexdigest()
                    if actual_hash.lower() != supplied_hash.lower():
                        errors.append(f"evidence {ev['evidence_id']}: content hash mismatch; evidence is stale and must be superseded/re-captured")
            except ValueError as exc:
                errors.append(f"evidence {ev['evidence_id']}: {exc}")
            except OSError as exc:
                errors.append(f"evidence {ev['evidence_id']}: cannot hash content: {exc}")
        for rid in ev["requirement_ids"]:
            if rid not in req_by_id:
                errors.append(f"evidence {ev['evidence_id']} references unknown requirement {rid}")
        for cid in ev["acceptance_criterion_ids"]:
            if cid not in all_criteria_ids:
                errors.append(f"evidence {ev['evidence_id']} references unknown criterion {cid}")
        for wid in ev["work_package_ids"]:
            if wid not in wp_docs:
                errors.append(f"evidence {ev['evidence_id']} references unknown WorkPackage {wid}")
        for gid in ev["planning_gate_ids"]:
            if gid not in {f"PG{i}" for i in range(9)}:
                errors.append(f"evidence {ev['evidence_id']} references unknown planning gate {gid}")

    def current_passing_evidence(evidence_id, context):
        ev = evidence_by_id.get(evidence_id)
        if not ev:
            errors.append(f"{context} references missing evidence {evidence_id}")
            return None
        if ev.get("status") != "CURRENT" or ev.get("result") != "PASS":
            errors.append(f"{context} references evidence {evidence_id} that is not CURRENT/PASS")
        return ev

    # Every PASS gate is evidence-backed, even before requesting baseline.
    gate_list = plan["planning_readiness_gates"]
    gates = {g["gate_id"]: g for g in gate_list}
    expected_gates = {f"PG{i}" for i in range(9)}
    if len(gates) != len(gate_list) or set(gates) != expected_gates:
        errors.append("planning_readiness_gates must contain PG0-PG8 exactly once")
    for gate_id, gate in gates.items():
        if gate["status"] == "PASS":
            if not gate.get("reviewer"):
                errors.append(f"{gate_id} PASS requires a named reviewer")
            checked_at = parse_time(gate.get("checked_at"))
            if not checked_at:
                errors.append(f"{gate_id} PASS requires timezone-aware checked_at")
            if not gate.get("evidence_refs"):
                errors.append(f"{gate_id} PASS requires at least one evidence reference")
            if gate.get("blockers"):
                errors.append(f"{gate_id} cannot PASS while blockers remain")
            for evidence_id in gate.get("evidence_refs", []):
                ev = current_passing_evidence(evidence_id, f"{gate_id}")
                if ev:
                    if gate_id not in ev.get("planning_gate_ids", []):
                        errors.append(f"{gate_id} evidence {evidence_id} is not explicitly linked back to that gate")
                    created_at = parse_time(ev.get("created_at"))
                    if checked_at and created_at and created_at > checked_at:
                        errors.append(f"{gate_id} checked_at predates evidence {evidence_id}")

    # Typed governance records have status-dependent evidence and resolution rules.
    for decision in plan.get("decisions", []):
        if decision.get("status") == "APPROVED" and (not decision.get("source_refs") or not decision.get("owner")):
            errors.append(f"decision {decision.get('decision_id')} APPROVED requires source_refs and owner")
    for assumption in plan.get("assumptions", []):
        status = assumption.get("status")
        if status == "CONFIRMED" and not assumption.get("evidence_refs"):
            errors.append(f"assumption {assumption.get('assumption_id')} CONFIRMED requires evidence_refs")
        if status in ("REJECTED", "INVALIDATED") and (not assumption.get("resolution") or not parse_time(assumption.get("resolved_at"))):
            errors.append(f"assumption {assumption.get('assumption_id')} {status} requires resolution and timezone-aware resolved_at")
        if status == "CONFIRMED":
            for evidence_id in assumption.get("evidence_refs", []):
                current_passing_evidence(evidence_id, f"assumption {assumption.get('assumption_id')}")
    for question in plan.get("open_questions", []):
        status = question.get("status")
        if status == "RESOLVED" and (not question.get("resolution") or not question.get("resolved_by") or not parse_time(question.get("resolved_at"))):
            errors.append(f"open question {question.get('question_id')} RESOLVED requires resolution, resolver and timezone-aware resolved_at")
        if status == "DEFERRED" and not question.get("decision_ref"):
            errors.append(f"open question {question.get('question_id')} DEFERRED requires decision_ref")
    for change in plan.get("change_log", []):
        status = change.get("status")
        if status in ("APPROVED", "IMPLEMENTED", "VERIFIED") and not change.get("approval_ref"):
            errors.append(f"change {change.get('change_id')} {status} requires approval_ref")
        if status == "VERIFIED" and not change.get("impact_analysis_ref"):
            errors.append(f"change {change.get('change_id')} VERIFIED requires impact_analysis_ref")

    # Risk semantics and evidence binding.
    risk_ids_list = [r.get("risk_id") for r in plan["risks"]]
    if len(risk_ids_list) != len(set(risk_ids_list)):
        errors.append("duplicate risk_id")
    risk_by_id = {risk.get("risk_id"): risk for risk in plan["risks"]}
    for risk in plan["risks"]:
        score_risk(risk, "risk", errors)
        if risk.get("assessment_status") == "ASSESSED":
            inherent = risk.get("inherent_assessment")
            residual = risk.get("residual_assessment")
            actions = risk.get("mitigation_actions")
            if not isinstance(inherent, dict) or not isinstance(residual, dict) or not isinstance(actions, list):
                errors.append(f"risk {risk.get('risk_id')} requires inherent_assessment, mitigation_actions, and residual_assessment")
            else:
                if abs(float(inherent.get("score", -1)) - float(risk.get("score", -2))) > 0.01:
                    errors.append(f"risk {risk.get('risk_id')} inherent_assessment.score must equal the validated inherent score")
                if inherent.get("level") != risk.get("level"):
                    errors.append(f"risk {risk.get('risk_id')} inherent_assessment.level must equal the validated inherent level")
                if float(residual.get("score", -1)) > float(inherent.get("score", -2)):
                    errors.append(f"risk {risk.get('risk_id')} residual score cannot exceed inherent score")
                residual_score = float(residual.get("score", -1))
                residual_floor = "LOW" if residual_score <= 1.79 else "MEDIUM" if residual_score <= 2.59 else "HIGH" if residual_score <= 3.59 else "CRITICAL"
                if residual.get("level") not in LEVEL_RANK or LEVEL_RANK.get(residual.get("level"), 0) < LEVEL_RANK[residual_floor]:
                    errors.append(f"risk {risk.get('risk_id')} residual_assessment.level is below the level implied by its score ({residual_floor})")
                if not parse_time(residual.get("assessed_at")) or not residual.get("reviewer"):
                    errors.append(f"risk {risk.get('risk_id')} residual assessment requires a timezone-aware date and reviewer")
                completed = [a for a in actions if a.get("status") == "COMPLETED"]
                if float(residual.get("score", -1)) < float(inherent.get("score", -2)) and not completed:
                    errors.append(f"risk {risk.get('risk_id')} cannot claim reduced residual score without completed mitigation actions")
                for action in actions:
                    if action.get("status") == "COMPLETED" and not action.get("evidence_refs"):
                        errors.append(f"risk {risk.get('risk_id')} completed mitigation {action.get('action_id')} requires evidence")
                    for evidence_id in action.get("evidence_refs", []):
                        current_passing_evidence(evidence_id, f"risk mitigation {action.get('action_id')}")
        for evidence_id in risk.get("evidence_refs", []) + risk.get("recovery_evidence_refs", []):
            current_passing_evidence(evidence_id, f"risk {risk.get('risk_id')}")
    for wp_id, wp in wp_docs.items():
        for risk_id in wp.get("risk_refs", []):
            risk = risk_by_id.get(risk_id)
            if risk and risk.get("level") in ("HIGH", "CRITICAL"):
                for vc in vc_by_wp[wp_id]:
                    level = vc.get("independence_requirements", {}).get("level")
                    if level == "SELF_CHECK_ALLOWED":
                        errors.append(f"WorkPackage {wp_id} has {risk.get('level')} risk {risk_id} but Verification Contract {vc.get('verification_contract_id')} allows self-check")
    risk_register = plan.get("risk_register_assessment")
    if risk_register:
        if risk_register.get("status") == "COMPLETE":
            if not risk_register.get("reviewer") or not parse_time(risk_register.get("assessed_at")):
                errors.append("COMPLETE risk_register_assessment requires reviewer and timezone-aware assessed_at")
            if not risk_register.get("evidence_refs"):
                errors.append("COMPLETE risk_register_assessment requires evidence_refs")
            for evidence_id in risk_register.get("evidence_refs", []):
                current_passing_evidence(evidence_id, "risk_register_assessment")

    # Load all operational records first (fixes prior order-dependent independent-review failure).
    record_groups = [
        ("execution_records", "er", "EXECUTION_RECORD", "execution_record_id"),
        ("verification_records", "vr", "VERIFICATION_RECORD", "verification_record_id"),
        ("completion_decisions", "cd", "COMPLETION_DECISION", "completion_decision_id"),
    ]
    records = {"EXECUTION_RECORD": {}, "VERIFICATION_RECORD": {}, "COMPLETION_DECISION": {}}
    record_schema = {"EXECUTION_RECORD": "er", "VERIFICATION_RECORD": "vr", "COMPLETION_DECISION": "cd"}
    for group_name, schema_key, record_type, id_field in record_groups:
        for entry in plan[group_name]:
            try:
                path = safe_resolve(bundle_root, entry["path"])
                doc = load_json(path)
            except ValueError as exc:
                errors.append(str(exc))
                continue
            validate_schema(doc, schema_key, str(path), errors)
            record_id = doc.get(id_field)
            if record_id != entry["record_id"]:
                errors.append(f"record id mismatch: {path}")
            if doc.get("record_type") != record_type:
                errors.append(f"record type mismatch in {path}; expected {record_type}")
            if record_id in records[record_type]:
                errors.append(f"duplicate {record_type} id {record_id}")
            records[record_type][record_id] = doc

    execution_records = records["EXECUTION_RECORD"]
    verification_records = records["VERIFICATION_RECORD"]
    completion_decisions = records["COMPLETION_DECISION"]

    # Attempt numbers are unique per WorkPackage/Execution Contract; retries append records.
    attempt_index = {}
    for record_id, record in execution_records.items():
        key = (record.get("work_package_ref", {}).get("id"), record.get("execution_contract_ref", {}).get("id"), record.get("attempt_number"))
        if key in attempt_index:
            errors.append(f"duplicate execution attempt number {key[2]} for WorkPackage/Execution Contract {key[0]}/{key[1]} ({attempt_index[key]} and {record_id})")
        attempt_index[key] = record_id

    # Pin execution and verification records to exact active OR archived contract revisions.
    for record_id, record in execution_records.items():
        wp_ref = record.get("work_package_ref", {})
        ec_ref = record.get("execution_contract_ref", {})
        wp_id, ec_id = wp_ref.get("id"), ec_ref.get("id")
        wp_doc = resolve_contract_ref(wp_ref, "WORK_PACKAGE")
        ec_doc = resolve_contract_ref(ec_ref, "EXECUTION")
        if not wp_doc:
            errors.append(f"Execution Record {record_id} references unknown WorkPackage revision {wp_ref}")
        if not ec_doc:
            errors.append(f"Execution Record {record_id} references unknown Execution Contract revision {ec_ref}")
        elif wp_doc and not exact_ref(ec_doc.get("work_package_ref"), "WORK_PACKAGE", wp_doc):
            errors.append(f"Execution Record {record_id} mixes WorkPackage and Execution Contract revisions")
        if record.get("execution_status") == "SUCCEEDED":
            if record.get("failure_details"):
                errors.append(f"SUCCEEDED Execution Record {record_id} must not contain failure_details")
            if any(not d.get("authorized", False) for d in record.get("deviations", [])):
                errors.append(f"SUCCEEDED Execution Record {record_id} contains an unauthorized deviation")
        if record.get("execution_status") in ("FAILED", "ABORTED") and not record.get("failure_details"):
            errors.append(f"failed/aborted Execution Record {record_id} requires failure_details")
        if record.get("attempt_number", 1) > 1 and not record.get("idempotency"):
            errors.append(f"retry Execution Record {record_id} requires explicit idempotency assessment")
        if record.get("idempotency") and record["idempotency"].get("guarantee") in ("AT_LEAST_ONCE", "UNKNOWN") and record.get("attempt_number", 1) > 1 and record["idempotency"].get("duplicate_effect_prevented") is not True:
            warnings.append(f"Execution Record {record_id} is a retry with non-idempotent/unknown guarantee; inspect side effects before acceptance")

    for record_id, record in verification_records.items():
        wp_ref = record.get("work_package_ref", {})
        vc_ref = record.get("verification_contract_ref", {})
        wp_id, vc_id = wp_ref.get("id"), vc_ref.get("id")
        wp_doc = resolve_contract_ref(wp_ref, "WORK_PACKAGE")
        vc_doc = resolve_contract_ref(vc_ref, "VERIFICATION")
        if not wp_doc:
            errors.append(f"Verification Record {record_id} references unknown WorkPackage revision {wp_ref}")
        if not vc_doc:
            errors.append(f"Verification Record {record_id} references unknown Verification Contract revision {vc_ref}")
        elif wp_doc and not exact_ref(vc_doc.get("work_package_ref"), "WORK_PACKAGE", wp_doc):
            errors.append(f"Verification Record {record_id} mixes WorkPackage and Verification Contract revisions")

        referenced_executors = set()
        for execution_ref in record.get("execution_record_refs", []):
            er_id = execution_ref.get("id")
            er_doc = execution_records.get(er_id)
            if not er_doc:
                errors.append(f"Verification Record {record_id} references missing Execution Record {er_id}")
                continue
            if execution_ref.get("record_type") != "EXECUTION_RECORD" or execution_ref.get("schema_version") != er_doc.get("schema_version"):
                errors.append(f"Verification Record {record_id} has wrong type/schema pin for Execution Record {er_id}")
            if er_doc.get("work_package_ref") != wp_ref:
                errors.append(f"Verification Record {record_id} references execution from another WorkPackage revision")
            referenced_executors.add(er_doc.get("executor_ref"))
        if vc_doc and vc_doc.get("independence_requirements", {}).get("level") in ("SEPARATE_REVIEWER", "INDEPENDENT_AUTHORITY"):
            if record.get("verifier_ref") in referenced_executors:
                errors.append(f"Verification Record {record_id} violates required reviewer independence")
            if not record.get("execution_record_refs"):
                errors.append(f"Verification Record {record_id} requires execution records for independence assessment")

        # A verification session is scoped to its own Verification Contract, not every criterion in the WP.
        if record.get("verification_status") == "PASSED":
            results = {x["criterion_id"]: x for x in record.get("criterion_results", [])}
            covered = {x.get("criterion_id") for x in (vc_doc or {}).get("criterion_coverage", [])}
            for criterion_id, result in results.items():
                if criterion_id not in covered:
                    errors.append(f"Verification Record {record_id} reports criterion {criterion_id} outside its Verification Contract coverage")
            if wp_doc:
                mandatory_ids = {c["criterion_id"] for c in wp_doc.get("acceptance_criteria", []) if c.get("requirement_level") == "MANDATORY"}
                if not set(results).issubset(mandatory_ids | {c["criterion_id"] for c in wp_doc.get("acceptance_criteria", [])}):
                    errors.append(f"Verification Record {record_id} contains an unknown WorkPackage criterion")
            for criterion_id in covered:
                criterion_result = results.get(criterion_id)
                if not criterion_result:
                    errors.append(f"PASSED Verification Record {record_id} lacks a result for criterion in its own coverage: {criterion_id}")
                    continue
                if criterion_result.get("result") not in ("PASSED", "NOT_APPLICABLE"):
                    errors.append(f"PASSED Verification Record {record_id} has a non-passing criterion result for {criterion_id}")
                if criterion_result.get("result") == "NOT_APPLICABLE" and not criterion_result.get("rationale"):
                    errors.append(f"NOT_APPLICABLE criterion {criterion_id} requires rationale")
                if criterion_result.get("result") == "PASSED" and vc_doc and vc_doc.get("traceability_requirements", {}).get("criterion_result_must_reference_evidence", True) and not criterion_result.get("evidence_refs"):
                    errors.append(f"PASSED criterion {criterion_id} in Verification Record {record_id} requires evidence references")
                for evidence_id in criterion_result.get("evidence_refs", []):
                    current_passing_evidence(evidence_id, f"criterion {criterion_id} in Verification Record {record_id}")
            if not record.get("evidence_refs"):
                errors.append(f"PASSED Verification Record {record_id} has no evidence references")
            for evidence_id in record.get("evidence_refs", []):
                current_passing_evidence(evidence_id, f"Verification Record {record_id}")
            if any(execution_records.get(x.get("id"), {}).get("execution_status") != "SUCCEEDED" for x in record.get("execution_record_refs", [])):
                errors.append(f"PASSED Verification Record {record_id} must reference only SUCCEEDED execution records")

    # Completion decisions aggregate all selected Execution/Verification Contracts.
    for decision_id, decision in completion_decisions.items():
        status = decision.get("decision_status")
        wp_ref = decision.get("work_package_ref", {})
        wp_id = wp_ref.get("id")
        wp_doc = resolve_contract_ref(wp_ref, "WORK_PACKAGE")
        if not wp_doc:
            errors.append(f"Completion Decision {decision_id} references unknown WorkPackage revision {wp_ref}")
        ec_docs_for_decision, ec_ids = [], set()
        vc_docs_for_decision, vc_ids = [], set()
        decision_ec_refs = decision.get("execution_contract_refs") or ([decision["execution_contract_ref"]] if decision.get("execution_contract_ref") else [])
        decision_vc_refs = decision.get("verification_contract_refs") or ([decision["verification_contract_ref"]] if decision.get("verification_contract_ref") else [])
        for ref in decision_ec_refs:
            doc = resolve_contract_ref(ref, "EXECUTION")
            if not doc:
                errors.append(f"Completion Decision {decision_id} references unknown Execution Contract revision {ref}")
                continue
            if ref.get("id") in ec_ids:
                errors.append(f"Completion Decision {decision_id} duplicates Execution Contract {ref.get('id')}")
            ec_ids.add(ref.get("id")); ec_docs_for_decision.append((ref, doc))
            if wp_doc and not exact_ref(doc.get("work_package_ref"), "WORK_PACKAGE", wp_doc):
                errors.append(f"Completion Decision {decision_id} Execution Contract {ref.get('id')} is pinned to another WorkPackage revision")
        for ref in decision_vc_refs:
            doc = resolve_contract_ref(ref, "VERIFICATION")
            if not doc:
                errors.append(f"Completion Decision {decision_id} references unknown Verification Contract revision {ref}")
                continue
            if ref.get("id") in vc_ids:
                errors.append(f"Completion Decision {decision_id} duplicates Verification Contract {ref.get('id')}")
            vc_ids.add(ref.get("id")); vc_docs_for_decision.append((ref, doc))
            if wp_doc and not exact_ref(doc.get("work_package_ref"), "WORK_PACKAGE", wp_doc):
                errors.append(f"Completion Decision {decision_id} Verification Contract {ref.get('id')} is pinned to another WorkPackage revision")
        if not ec_docs_for_decision:
            errors.append(f"Completion Decision {decision_id} requires at least one resolvable Execution Contract")
        if not vc_docs_for_decision:
            errors.append(f"Completion Decision {decision_id} requires at least one resolvable Verification Contract")
        if decision.get("schema_version") == "1.1.0" and decision.get("aggregation_policy") != "ALL_REFERENCED_CONTRACTS_AND_MANDATORY_CRITERIA_MUST_PASS":
            errors.append(f"Completion Decision {decision_id} must use the mandatory all-contract aggregation policy")

        if status in ("ACCEPTED", "ACCEPTED_WITH_WAIVER"):
            if decision.get("unresolved_items"):
                errors.append(f"accepted decision {decision_id} has unresolved items")
            if status == "ACCEPTED_WITH_WAIVER" and not decision.get("waiver_refs"):
                errors.append(f"waiver decision {decision_id} has no waiver reference")
            er_seen_by_contract = defaultdict(list)
            if not decision.get("execution_record_refs"):
                errors.append(f"accepted decision {decision_id} has no Execution Record")
            for rr in decision.get("execution_record_refs", []):
                er = execution_records.get(rr.get("id"))
                if not er:
                    errors.append(f"accepted decision {decision_id} references missing Execution Record {rr.get('id')}")
                    continue
                if rr.get("record_type") != "EXECUTION_RECORD" or rr.get("schema_version") != er.get("schema_version"):
                    errors.append(f"accepted decision {decision_id} has wrong type/schema pin for Execution Record {rr.get('id')}")
                if er.get("execution_status") != "SUCCEEDED":
                    errors.append(f"accepted decision {decision_id} relies on non-SUCCEEDED execution {rr.get('id')}")
                if er.get("work_package_ref") != wp_ref:
                    errors.append(f"accepted decision {decision_id} mixes execution WorkPackage revisions")
                ec_ref_id = er.get("execution_contract_ref", {}).get("id")
                if ec_ref_id not in ec_ids:
                    errors.append(f"accepted decision {decision_id} includes execution under unselected contract {ec_ref_id}")
                else:
                    er_seen_by_contract[ec_ref_id].append(er)
                if any(not dev.get("authorized", False) for dev in er.get("deviations", [])):
                    errors.append(f"accepted decision {decision_id} has unauthorized execution deviation")
            for ref, _ in ec_docs_for_decision:
                if not er_seen_by_contract.get(ref.get("id")):
                    errors.append(f"accepted decision {decision_id} lacks a successful Execution Record for contract {ref.get('id')}")

            vr_seen_by_contract = defaultdict(list)
            aggregate_results = defaultdict(list)
            if not decision.get("verification_record_refs"):
                errors.append(f"accepted decision {decision_id} has no Verification Record")
            for rr in decision.get("verification_record_refs", []):
                vr = verification_records.get(rr.get("id"))
                if not vr:
                    errors.append(f"accepted decision {decision_id} references missing Verification Record {rr.get('id')}")
                    continue
                if rr.get("record_type") != "VERIFICATION_RECORD" or rr.get("schema_version") != vr.get("schema_version"):
                    errors.append(f"accepted decision {decision_id} has wrong type/schema pin for Verification Record {rr.get('id')}")
                if vr.get("verification_status") != "PASSED":
                    errors.append(f"accepted decision {decision_id} relies on non-PASSED verification {rr.get('id')}")
                if vr.get("work_package_ref") != wp_ref:
                    errors.append(f"accepted decision {decision_id} mixes verification WorkPackage revisions")
                vc_ref_id = vr.get("verification_contract_ref", {}).get("id")
                if vc_ref_id not in vc_ids:
                    errors.append(f"accepted decision {decision_id} includes verification under unselected contract {vc_ref_id}")
                else:
                    vr_seen_by_contract[vc_ref_id].append(vr)
                for cr in vr.get("criterion_results", []):
                    aggregate_results[cr.get("criterion_id")].append((cr.get("result"), rr.get("id")))
            for ref, _ in vc_docs_for_decision:
                if not vr_seen_by_contract.get(ref.get("id")):
                    errors.append(f"accepted decision {decision_id} lacks a PASSED Verification Record for contract {ref.get('id')}")
            if wp_doc:
                for criterion in wp_doc.get("acceptance_criteria", []):
                    if criterion.get("requirement_level") != "MANDATORY":
                        continue
                    cid = criterion.get("criterion_id")
                    results = aggregate_results.get(cid, [])
                    if not results:
                        errors.append(f"accepted decision {decision_id} lacks aggregated result for mandatory criterion {cid}")
                    elif any(result not in ("PASSED", "NOT_APPLICABLE") for result, _ in results):
                        errors.append(f"accepted decision {decision_id} has conflicting/non-passing result for mandatory criterion {cid}")
                    elif all(result == "NOT_APPLICABLE" for result, _ in results):
                        errors.append(f"accepted decision {decision_id} cannot mark mandatory criterion {cid} NOT_APPLICABLE in every verification session")

    # Baseline gate: all controls are required, but PASS is not trusted without evidence.
    if require_baseline:
        if plan.get("status") != "BASELINED":
            errors.append("--require-baseline requires plan status BASELINED")
        if set(gates) != expected_gates or any(gates.get(g, {}).get("status") != "PASS" for g in expected_gates):
            errors.append("all PG0-PG8 gates must be PASS")
        blocking_questions = [q for q in plan.get("open_questions", []) if q.get("blocking") and q.get("status") in ("OPEN", "BLOCKED")]
        if blocking_questions:
            errors.append(f"blocking open questions prevent baseline: {[q.get('question_id') for q in blocking_questions]}")
        unresolved_assumptions = [a for a in plan.get("assumptions", []) if a.get("status") in ("OPEN", "INVALIDATED")]
        if unresolved_assumptions:
            errors.append(f"open/invalidated assumptions prevent baseline: {[a.get('assumption_id') for a in unresolved_assumptions]}")
        if any(str(r.get("status", "")).upper() in ("UNRESOLVED", "DEFERRED_APPROVAL_REQUIRED", "BLOCKED") for r in req_list):
            errors.append("unresolved/blocking requirements prevent baseline")
        if not risk_register or risk_register.get("status") != "COMPLETE":
            errors.append("baseline requires risk_register_assessment.status=COMPLETE")
        if any(r.get("assessment_status") != "ASSESSED" for r in plan["risks"]):
            errors.append("baseline cannot contain UNASSESSED risks")

    # Human-readable plan documentation and per-phase files check (non-blocking warning for minimal test fixtures).
    for doc_name in ("README.md", "decisions.md", "change-log.md"):
        doc_path = bundle_root / doc_name
        if not doc_path.is_file() or not doc_path.read_text(encoding="utf-8", errors="ignore").strip():
            warnings.append(f"plan documentation file missing or empty: {doc_name}")
    phases_dir = bundle_root / "phases"
    for phase in plan.get("phases", []):
        pid = phase.get("phase_id", "")
        if pid:
            matches = list(phases_dir.glob(f"{pid}-*.md")) + list(phases_dir.glob(f"{pid}.md")) if phases_dir.is_dir() else []
            if not any(m.is_file() and m.read_text(encoding="utf-8", errors="ignore").strip() for m in matches):
                warnings.append(f"phase documentation file missing or empty for {pid} under phases/{pid}-<slug>.md")

    return errors, warnings, plan


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("--require-baseline", action="store_true")
    parser.add_argument("--evidence-root", type=Path)
    args = parser.parse_args()
    errors, warnings, plan = validate_bundle(args.manifest, args.require_baseline, args.evidence_root)
    if plan is None:
        for error in errors:
            print("ERROR:", error)
        return 2
    if errors:
        print(f"FAIL: {len(errors)} error(s), {len(warnings)} warning(s)")
        for error in errors:
            print("ERROR:", error)
        for warning in warnings:
            print("WARNING:", warning)
        return 1
    print(
        f"PASS: plan {plan['plan_id']} manifest {plan['schema_version']}; "
        f"{len(plan['work_packages'])} WorkPackage(s), {len(plan['execution_contracts'])} Execution Contract(s), "
        f"{len(plan['verification_contracts'])} Verification Contract(s); requirement coverage, exact pins, "
        "DAG/wave order, evidence content hashes, risk treatment/residual scoring, revision history, multi-contract aggregation, records, and completion decisions checked."
    )
    if not args.require_baseline:
        print("NOTE: structural/semantic validation passed; baseline approval was not requested or established.")
    for warning in warnings:
        print("WARNING:", warning)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
