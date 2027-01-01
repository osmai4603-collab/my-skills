#!/usr/bin/env python3
"""Structural and semantic validator for an execution-plan JSON manifest.

Usage:
  python3 validation/validate_plan.py path/to/execution-plan.json
  python3 validation/validate_plan.py path/to/execution-plan.json --require-baseline

The validator applies the Draft 2020-12 JSON Schema and checks semantic references,
requirement traceability, readiness gates, evidence artifacts, calibrated risks, DAG
integrity, phase/task consistency, and schedule-wave ordering. It does not judge whether
a requirement is substantively correct or whether actual parallel execution is safe.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from collections import defaultdict, deque
from pathlib import Path
from typing import Any

try:
    from jsonschema import Draft202012Validator, FormatChecker
except ImportError:  # pragma: no cover - exercised by dependency diagnostics
    Draft202012Validator = None  # type: ignore[assignment]
    FormatChecker = None  # type: ignore[assignment]

SCHEMA_VERSION = "2.0.0"
LEGACY_SCHEMA_VERSION = "1.0.0"
LEGACY_SCHEMA_VERSIONS = {"1.0.0", "1.1.0"}
SUPPORTED_SCHEMA_VERSIONS = {SCHEMA_VERSION} | LEGACY_SCHEMA_VERSIONS
READINESS_GATE_IDS = {f"PG{i}" for i in range(9)}
EVIDENCE_STATUSES = {"CURRENT", "STALE", "INCOMPLETE"}
EVIDENCE_RESULTS = {"PASS", "FAIL", "NOT_RUN", "INCONCLUSIVE"}
RISK_LEVEL_ORDER = {"LOW": 1, "MEDIUM": 2, "HIGH": 3, "CRITICAL": 4}
RISK_WEIGHTS = {
    "impact": 3,
    "reversibility": 3,
    "data_sensitivity": 3,
    "scope": 2,
    "uncertainty": 2,
    "concurrency_external_effects": 2,
}
PLAN_STATUSES = {
    "DRAFT", "READY_WITH_OPEN_ITEMS", "BASELINED", "IN_PROGRESS",
    "ON_HOLD", "REPLANNING", "COMPLETED", "CANCELLED",
}
REQ_SCOPES = {
    "IN_SCOPE", "OUT_OF_SCOPE_APPROVED", "UNRESOLVED",
    "DUPLICATE_LINKED", "DEFERRED_APPROVAL_REQUIRED",
}
TASK_STATUSES = {
    "NOT_STARTED", "READY", "IN_PROGRESS", "BLOCKED",
    "IMPLEMENTED_PENDING_VERIFICATION", "DONE", "CANCELLED",
}
PARALLEL_CLASSES = {
    "PARALLEL_CANDIDATE", "PARALLEL_CONDITIONAL",
    "SEQUENTIAL_REQUIRED", "UNASSESSED",
}
ID_PATTERNS = {
    "source_id": re.compile(r"^SRC-[0-9]{3,}$"),
    "requirement_id": re.compile(r"^REQ-[0-9]{3,}$"),
    "phase_id": re.compile(r"^P[0-9]+$"),
    "work_package_id": re.compile(r"^P[0-9]+-[0-9]{2,}$"),
    "task_id": re.compile(r"^P[0-9]+-[0-9]{2,}$"),
    "criterion_id": re.compile(r"^AC-[0-9]{3,}$"),
    "wave_id": re.compile(r"^WAVE-[0-9]{3,}$"),
}


HARD_ESCALATION_TRIGGERS = {
    "production_data_deletion",
    "real_financial_posting_or_movement",
    "production_credentials_or_privilege_changes",
    "irreversible_external_transaction",
}


def calculate_risk_score(
    factors: dict[str, Any], hard_escalation_triggers: list[str] | None = None
) -> tuple[float, str]:
    """Return weighted risk score and calibrated level using the published matrix."""
    if set(factors) != set(RISK_WEIGHTS):
        raise ValueError(f"risk factors must be exactly: {', '.join(RISK_WEIGHTS)}")
    for name, value in factors.items():
        if isinstance(value, bool) or not isinstance(value, int) or not 1 <= value <= 5:
            raise ValueError(f"risk factor {name} must be an integer from 1 to 5")
    triggers = hard_escalation_triggers or []
    if not isinstance(triggers, list) or any(not isinstance(item, str) for item in triggers):
        raise ValueError("hard_escalation_triggers must be an array of strings")
    unknown_triggers = set(triggers) - HARD_ESCALATION_TRIGGERS
    if unknown_triggers:
        raise ValueError(f"unknown hard escalation triggers: {', '.join(sorted(unknown_triggers))}")
    total_weight = sum(RISK_WEIGHTS.values())
    score = sum(RISK_WEIGHTS[name] * factors[name] for name in RISK_WEIGHTS) / total_weight
    # Explicit operational triggers and severe factor scores cannot be averaged away.
    if triggers or any(factors[name] == 5 for name in (
        "impact", "reversibility", "data_sensitivity", "concurrency_external_effects"
    )):
        level = "CRITICAL"
    elif any(factors[name] >= 4 for name in (
        "impact", "reversibility", "data_sensitivity", "concurrency_external_effects"
    )):
        level = "HIGH"
    elif score >= 3.60:
        level = "CRITICAL"
    elif score >= 2.60:
        level = "HIGH"
    elif score >= 1.80:
        level = "MEDIUM"
    else:
        level = "LOW"
    return round(score, 2), level


def load_json_schema(schema_path: Path) -> dict[str, Any]:
    with schema_path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def validate_manifest_schema(plan: dict[str, Any], root: Path) -> list[str]:
    """Validate shape against the current or retained legacy JSON Schema."""
    if Draft202012Validator is None or FormatChecker is None:
        return ["jsonschema>=4.18,<5 is required; install execution-plan-engineering/requirements.txt"]
    version = plan.get("schema_version")
    if version == SCHEMA_VERSION:
        schema_path = root / "execution-plan-engineering" / "templates" / "execution-plan.schema.json"
    elif version == "1.1.0":
        schema_path = root / "execution-plan-engineering" / "templates" / "legacy" / "execution-plan-v1.1.0.schema.json"
    elif version == LEGACY_SCHEMA_VERSION:
        schema_path = root / "execution-plan-engineering" / "templates" / "legacy" / "execution-plan-v1.0.0.schema.json"
    else:
        return [f"unsupported schema_version {version!r}; supported: {', '.join(sorted(SUPPORTED_SCHEMA_VERSIONS))}"]
    try:
        schema = load_json_schema(schema_path)
        Draft202012Validator.check_schema(schema)
        validator = Draft202012Validator(schema, format_checker=FormatChecker())
        issues = sorted(validator.iter_errors(plan), key=lambda item: (list(map(str, item.absolute_path)), item.message))
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        return [f"cannot load/validate JSON Schema: {exc}"]
    errors: list[str] = []
    for issue in issues:
        location = ".".join(str(part) for part in issue.absolute_path) or "$"
        errors.append(f"JSON Schema violation at {location}: {issue.message}")
    return errors


class PlanValidator:
    def __init__(self, plan: dict[str, Any], require_baseline: bool = False):
        self.plan = plan
        self.require_baseline = require_baseline
        self.errors: list[str] = []
        self.warnings: list[str] = []

    def error(self, message: str) -> None:
        self.errors.append(message)

    def warn(self, message: str) -> None:
        self.warnings.append(message)

    @staticmethod
    def _is_list(value: Any) -> bool:
        return isinstance(value, list)

    @staticmethod
    def _ids(items: list[dict[str, Any]], field: str, label: str) -> set[str]:
        return {str(item.get(field)) for item in items if isinstance(item, dict) and item.get(field)}

    def _require_array(self, key: str) -> list[dict[str, Any]]:
        value = self.plan.get(key)
        if not isinstance(value, list):
            self.error(f"'{key}' must be an array")
            return []
        for index, item in enumerate(value):
            if not isinstance(item, dict):
                self.error(f"'{key}[{index}]' must be an object")
        return [x for x in value if isinstance(x, dict)]

    def _unique_ids(self, items: list[dict[str, Any]], field: str, label: str) -> set[str]:
        seen: set[str] = set()
        for index, item in enumerate(items):
            value = item.get(field)
            if not isinstance(value, str) or not value.strip():
                self.error(f"{label}[{index}] is missing non-empty '{field}'")
                continue
            if value in seen:
                self.error(f"duplicate {field}: {value}")
            seen.add(value)
            pattern = ID_PATTERNS.get(field)
            if pattern and not pattern.match(value):
                self.error(f"{field} '{value}' does not match required format")
        return seen

    def validate_top_level(self) -> None:
        wp_key = "tasks" if self.plan.get("schema_version") in LEGACY_SCHEMA_VERSIONS else "work_packages"
        required = [
            "schema_version", "plan_id", "plan_version", "title", "status",
            "sources", "requirements", "phases", wp_key, "schedule_waves",
            "decisions", "assumptions", "open_questions", "risks", "change_log",
        ]
        for field in required:
            if field not in self.plan:
                self.error(f"missing top-level field '{field}'")
        if self.plan.get("schema_version") not in SUPPORTED_SCHEMA_VERSIONS:
            self.error(f"schema_version must be one of {sorted(SUPPORTED_SCHEMA_VERSIONS)}")
        if self.plan.get("status") not in PLAN_STATUSES:
            self.error(f"invalid plan status: {self.plan.get('status')!r}")
        if not isinstance(self.plan.get("plan_id"), str) or not re.match(r"^PLAN-[A-Z0-9_-]+$", self.plan.get("plan_id", "")):
            self.error("plan_id must match PLAN-<UPPERCASE_SLUG>")
        for field in ("sources", "requirements", "phases", wp_key, "schedule_waves", "decisions", "assumptions", "open_questions", "risks", "change_log"):
            self._require_array(field)

    def validate_readiness_gates(self, evidence_by_id: dict[str, dict[str, Any]]) -> None:
        gates = self.plan.get("planning_readiness_gates")
        if not isinstance(gates, list):
            if self.plan.get("schema_version") in {SCHEMA_VERSION, "1.1.0"}:
                self.error("planning_readiness_gates must be an array")
            elif self.require_baseline or self.plan.get("status") in {"BASELINED", "IN_PROGRESS", "COMPLETED"}:
                self.error("legacy schema 1.0.0 cannot qualify a baseline; migrate to schema 1.1.0 and complete PG0-PG8")
            return
        seen: set[str] = set()
        for gate in gates:
            if not isinstance(gate, dict):
                continue
            gid = gate.get("gate_id")
            if gid in seen:
                self.error(f"duplicate planning readiness gate {gid}")
            seen.add(gid)
            refs = gate.get("evidence_refs", [])
            if not isinstance(refs, list):
                self.error(f"planning gate {gid} evidence_refs must be an array")
                refs = []
            if gate.get("status") == "PASS":
                if not gate.get("reviewer") or not gate.get("checked_at") or not refs:
                    self.error(f"PASS planning gate {gid} requires reviewer, checked_at, and evidence_refs")
                if gate.get("blockers"):
                    self.error(f"PASS planning gate {gid} cannot retain blockers")
                for evidence_id in refs:
                    evidence = evidence_by_id.get(evidence_id)
                    if not evidence:
                        self.error(f"planning gate {gid} references unknown evidence {evidence_id}")
                    elif gid not in evidence.get("planning_gate_ids", []):
                        self.error(f"evidence {evidence_id} does not declare support for planning gate {gid}")
                    elif evidence.get("status") != "CURRENT" or evidence.get("result") != "PASS":
                        self.error(f"planning gate {gid} evidence {evidence_id} is not CURRENT/PASS")
                    elif evidence.get("evidence_type") not in {"FILE", "COMMAND_OUTPUT", "TEST_REPORT"}:
                        self.error(f"planning gate {gid} evidence {evidence_id} must resolve to a local verifiable artifact")
            elif gate.get("status") == "BLOCKED" and not gate.get("blockers"):
                self.error(f"BLOCKED planning gate {gid} must list at least one blocker")
        if self.plan.get("schema_version") == SCHEMA_VERSION and seen != READINESS_GATE_IDS:
            missing = sorted(READINESS_GATE_IDS - seen)
            extra = sorted(seen - READINESS_GATE_IDS)
            self.error(f"planning readiness gates must contain each PG0-PG8 exactly once; missing={missing}, extra={extra}")
        baseline_requested = self.require_baseline or self.plan.get("status") in {"BASELINED", "IN_PROGRESS", "COMPLETED"}
        if baseline_requested:
            if self.plan.get("schema_version") in LEGACY_SCHEMA_VERSIONS:
                self.error(f"legacy schema {self.plan.get('schema_version')} cannot qualify a baseline; migrate to schema {SCHEMA_VERSION} and complete PG0-PG8")
            else:
                for gate_id in sorted(READINESS_GATE_IDS):
                    gate = next((item for item in gates if isinstance(item, dict) and item.get("gate_id") == gate_id), None)
                    if not gate or gate.get("status") != "PASS":
                        self.error(f"baseline blocked: planning readiness gate {gate_id} is not PASS")

    def validate_evidence_registry(self) -> dict[str, dict[str, Any]]:
        evidence = self.plan.get("evidence_registry", [])
        if not isinstance(evidence, list):
            if self.plan.get("schema_version") in {SCHEMA_VERSION, "1.1.0"}:
                self.error("evidence_registry must be an array")
            return {}
        by_id: dict[str, dict[str, Any]] = {}
        for index, item in enumerate(evidence):
            if not isinstance(item, dict):
                continue
            eid = item.get("evidence_id")
            if not isinstance(eid, str) or not eid:
                self.error(f"evidence_registry[{index}] is missing evidence_id")
                continue
            if eid in by_id:
                self.error(f"duplicate evidence_id {eid}")
            by_id[eid] = item
            if item.get("status") not in EVIDENCE_STATUSES:
                self.error(f"evidence {eid} has invalid status")
            if item.get("result") not in EVIDENCE_RESULTS:
                self.error(f"evidence {eid} has invalid result")
            if item.get("status") == "CURRENT":
                if item.get("evidence_type") in {"FILE", "COMMAND_OUTPUT", "TEST_REPORT"} and (not item.get("locator") or not item.get("created_at") or not item.get("produced_by")):
                    self.error(f"CURRENT local evidence {eid} needs locator, created_at, and produced_by")
                if item.get("evidence_type") in {"COMMAND_OUTPUT", "TEST_REPORT"} and not item.get("code_revision"):
                    self.error(f"CURRENT evidence {eid} of type {item.get('evidence_type')} needs code_revision")
        return by_id

    def validate_risks(self) -> None:
        risks = self.plan.get("risks", [])
        if not isinstance(risks, list):
            return
        risk_ids: set[str] = set()
        for risk in risks:
            if not isinstance(risk, dict):
                continue
            rid = risk.get("risk_id")
            if rid in risk_ids:
                self.error(f"duplicate risk_id {rid}")
            risk_ids.add(rid)
            if risk.get("assessment_status") == "ASSESSED":
                if not isinstance(risk.get("owner"), str) or not risk.get("owner", "").strip():
                    self.error(f"assessed risk {rid} must have a named owner")
                try:
                    expected_score, expected_level = calculate_risk_score(
                        risk.get("factors", {}), risk.get("hard_escalation_triggers", [])
                    )
                except (TypeError, ValueError) as exc:
                    self.error(f"risk {rid} has invalid factors: {exc}")
                    continue
                actual_score = risk.get("weighted_score")
                if isinstance(actual_score, bool) or not isinstance(actual_score, (int, float)) or abs(float(actual_score) - expected_score) > 0.02:
                    self.error(f"risk {rid} weighted_score does not match calibrated score {expected_score:.2f}")
                actual_level = risk.get("level")
                if actual_level not in RISK_LEVEL_ORDER or RISK_LEVEL_ORDER[actual_level] < RISK_LEVEL_ORDER[expected_level]:
                    self.error(f"risk {rid} level cannot be lower than calculated level {expected_level}")
                elif RISK_LEVEL_ORDER[actual_level] > RISK_LEVEL_ORDER[expected_level] and not str(risk.get("manual_escalation_rationale") or "").strip():
                    self.error(f"risk {rid} manual_escalation_rationale is required to raise level above {expected_level}")
            elif risk.get("assessment_status") == "UNASSESSED":
                if risk.get("level") not in {None, "UNKNOWN"}:
                    self.error(f"unassessed risk {rid} must have level UNKNOWN")
                if risk.get("hard_escalation_triggers") is not None:
                    self.error(f"unassessed risk {rid} hard_escalation_triggers must be null until assessed")
                if risk.get("manual_escalation_rationale"):
                    self.warn(f"unassessed risk {rid} cannot apply manual level escalation until assessed")
                if not risk.get("limitations"):
                    self.error(f"unassessed risk {rid} must document limitations")
                if self.require_baseline or self.plan.get("status") in {"BASELINED", "IN_PROGRESS", "COMPLETED"}:
                    self.error(f"baseline blocked: risk {rid} is UNASSESSED")
                else:
                    self.warn(f"risk {rid} is UNASSESSED and must be reassessed before baseline")
            residual = risk.get("residual_assessment")
            if isinstance(residual, dict) and residual.get("level") in RISK_LEVEL_ORDER and risk.get("level") in RISK_LEVEL_ORDER:
                if RISK_LEVEL_ORDER[residual["level"]] < RISK_LEVEL_ORDER[risk["level"]]:
                    completed_mitigations = [
                        m for m in risk.get("mitigation_actions", [])
                        if isinstance(m, dict) and m.get("status") == "COMPLETED"
                    ]
                    if not completed_mitigations:
                        self.error(f"risk {rid} cannot lower residual_assessment below inherent level without at least one COMPLETED mitigation_action")

    def validate_evidence_files(self, evidence_by_id: dict[str, dict[str, Any]], evidence_root: Path) -> None:
        root = evidence_root.resolve()
        for evidence_id, item in evidence_by_id.items():
            if item.get("status") != "CURRENT":
                continue
            evidence_type = item.get("evidence_type")
            if evidence_type not in {"FILE", "COMMAND_OUTPUT", "TEST_REPORT"}:
                continue
            locator = item.get("locator")
            if not isinstance(locator, str) or not locator.strip():
                self.error(f"evidence {evidence_id} has empty file locator")
                continue
            candidate = Path(locator)
            if (candidate.is_absolute() or ".." in locator.split("/") or "\\" in locator
                    or re.match(r"^[A-Za-z]:", locator) or locator.startswith("//")):
                self.error(f"evidence {evidence_id} locator must be a portable relative path using '/' and without '..': {locator}")
                continue
            try:
                resolved = (root / candidate).resolve(strict=True)
            except FileNotFoundError:
                self.error(f"evidence {evidence_id} artifact does not exist: {locator}")
                continue
            except OSError as exc:
                self.error(f"evidence {evidence_id} artifact cannot be inspected: {locator}: {exc}")
                continue
            if not resolved.is_relative_to(root):
                self.error(f"evidence {evidence_id} locator escapes evidence root: {locator}")
                continue
            if not resolved.is_file():
                self.error(f"evidence {evidence_id} artifact is not a file: {locator}")
                continue
            if item.get("result") == "PASS":
                try:
                    raw_bytes = resolved.read_bytes()
                except OSError as exc:
                    self.error(f"evidence {evidence_id} artifact cannot be read: {locator}: {exc}")
                    continue
                if len(raw_bytes) == 0 or not raw_bytes.decode("utf-8", errors="ignore").strip():
                    self.error(f"evidence {evidence_id} artifact is empty; CURRENT/PASS evidence must contain substantive output: {locator}")
                    continue
                declared_sha = item.get("sha256")
                if isinstance(declared_sha, str) and declared_sha:
                    actual_sha = hashlib.sha256(raw_bytes).hexdigest()
                    if actual_sha != declared_sha:
                        self.error(f"evidence {evidence_id} sha256 mismatch (expected {declared_sha}, got {actual_sha})")
                        continue
            for covered in item.get("covered_files", []):
                if not isinstance(covered, dict):
                    continue
                cpath = covered.get("path", "")
                csha = covered.get("sha256", "")
                if not cpath or not csha:
                    continue
                ccand = Path(cpath)
                if ccand.is_absolute() or ".." in cpath.split("/") or "\\" in cpath:
                    self.error(f"evidence {evidence_id} covered_files path must be relative: {cpath}")
                    continue
                try:
                    cresolved = (root / ccand).resolve(strict=True)
                    if cresolved.is_relative_to(root) and cresolved.is_file():
                        if hashlib.sha256(cresolved.read_bytes()).hexdigest() != csha:
                            self.error(f"evidence {evidence_id} is STALE: covered file {cpath} hash changed")
                except OSError:
                    self.error(f"evidence {evidence_id} is STALE: covered file {cpath} is missing")

    def _wp_list(self, obj: dict[str, Any], key_new: str = "work_package_ids", key_old: str = "task_ids") -> list[Any]:
        if self.plan.get("schema_version") in LEGACY_SCHEMA_VERSIONS:
            return obj.get(key_old, [])
        return obj.get(key_new, [])

    def _wp_id(self, obj: dict[str, Any]) -> Any:
        if self.plan.get("schema_version") in LEGACY_SCHEMA_VERSIONS:
            return obj.get("task_id")
        return obj.get("work_package_id")

    def validate(self) -> tuple[list[str], list[str]]:
        self.validate_top_level()
        is_legacy = self.plan.get("schema_version") in LEGACY_SCHEMA_VERSIONS
        if is_legacy:
            self.warn(f"legacy manifest schema {self.plan.get('schema_version')} is accepted for inspection only; migrate to {SCHEMA_VERSION} before baseline qualification")
        sources = self._require_array("sources")
        requirements = self._require_array("requirements")
        phases = self._require_array("phases")
        tasks = self._require_array("tasks" if is_legacy else "work_packages")
        waves = self._require_array("schedule_waves")
        evidence_by_id = self.validate_evidence_registry()
        self.validate_readiness_gates(evidence_by_id)
        self.validate_risks()

        source_ids = self._unique_ids(sources, "source_id", "sources")
        req_ids = self._unique_ids(requirements, "requirement_id", "requirements")
        phase_ids = self._unique_ids(phases, "phase_id", "phases")
        id_field = "task_id" if is_legacy else "work_package_id"
        task_ids = self._unique_ids(tasks, id_field, "tasks" if is_legacy else "work_packages")
        wave_ids = self._unique_ids(waves, "wave_id", "schedule_waves")

        criterion_owner: dict[str, str] = {}
        criterion_req_map: dict[str, set[str]] = {}
        task_req_map: dict[str, set[str]] = {}
        task_phase_map: dict[str, str] = {}
        graph: dict[str, set[str]] = defaultdict(set)  # prerequisite -> dependent
        indegree = {task_id: 0 for task_id in task_ids}

        # Source records and review transparency.
        valid_source_types = {"USER_REQUEST", "SPECIFICATION", "ADR", "API_CONTRACT", "CODE", "TEST", "OPERATIONAL", "REGULATORY", "OTHER"}
        for source in sources:
            if source.get("review_status") not in {"REVIEWED", "PARTIALLY_REVIEWED", "NOT_ACCESSIBLE", "NOT_REVIEWED"}:
                self.error(f"source {source.get('source_id')} has invalid review_status")
            if source.get("type") not in valid_source_types:
                self.error(f"source {source.get('source_id')} has invalid type")
            if not source.get("reference"):
                self.error(f"source {source.get('source_id')} has no reference")
            if source.get("review_status") in {"NOT_ACCESSIBLE", "NOT_REVIEWED", "PARTIALLY_REVIEWED"}:
                self.warn(f"source {source.get('source_id')} is not fully reviewed")

        # Requirement -> source/task/acceptance traceability.
        requirement_by_id = {r.get("requirement_id"): r for r in requirements}
        for req in requirements:
            rid = req.get("requirement_id", "<missing>")
            if req.get("scope") not in REQ_SCOPES:
                self.error(f"requirement {rid} has invalid scope")
            if req.get("status") not in {"CAPTURED", "IN_SCOPE", "OUT_OF_SCOPE_APPROVED", "UNRESOLVED", "DUPLICATE_LINKED", "DEFERRED_APPROVAL_REQUIRED", "IMPLEMENTED_PENDING_VERIFICATION", "VERIFIED", "BLOCKED"}:
                self.error(f"requirement {rid} has invalid status")
            if req.get("priority") not in {"MUST", "SHOULD", "COULD", "UNRANKED"}:
                self.error(f"requirement {rid} has invalid priority")
            if req.get("type") not in {"FUNCTIONAL", "BUSINESS_RULE", "DATA", "INTEGRATION", "SECURITY", "PERFORMANCE", "RELIABILITY", "OPERABILITY", "COMPATIBILITY", "QUALITY", "DOCUMENTATION", "CONSTRAINT", "ENABLER"}:
                self.error(f"requirement {rid} has invalid type")
            if not str(req.get("statement", "")).strip():
                self.error(f"requirement {rid} has empty statement")
            parent_id = req.get("parent_requirement_id")
            if parent_id and parent_id not in req_ids:
                self.error(f"requirement {rid} references unknown parent requirement {parent_id}")
            req_source_ids = req.get("source_ids", [])
            if not isinstance(req_source_ids, list) or not req_source_ids:
                self.error(f"requirement {rid} must reference at least one source")
            else:
                for sid in req_source_ids:
                    if sid not in source_ids:
                        self.error(f"requirement {rid} references unknown source {sid}")
            linked_tasks = self._wp_list(req)
            linked_acs = req.get("acceptance_criterion_ids", [])
            if not isinstance(linked_tasks, list):
                self.error(f"requirement {rid} task_ids must be an array")
                linked_tasks = []
            if not isinstance(linked_acs, list):
                self.error(f"requirement {rid} acceptance_criterion_ids must be an array")
                linked_acs = []
            for tid in linked_tasks:
                if tid not in task_ids:
                    self.error(f"requirement {rid} references unknown task {tid}")
            for aid in linked_acs:
                if aid not in criterion_owner:
                    # May be populated after the task pass; checked again below.
                    pass
            if req.get("scope") == "OUT_OF_SCOPE_APPROVED":
                if not req.get("disposition_reason") or not req.get("approval_reference"):
                    self.error(f"out-of-scope requirement {rid} needs disposition_reason and approval_reference")
                if linked_tasks or linked_acs:
                    self.error(f"out-of-scope requirement {rid} must not be mapped to implementation tasks or acceptance criteria")
            if req.get("scope") == "DUPLICATE_LINKED":
                parent = req.get("duplicate_of") or req.get("parent_requirement_id")
                if not parent or parent not in req_ids or parent == rid:
                    self.error(f"duplicate requirement {rid} must link to a different existing requirement")
                if linked_tasks or linked_acs:
                    self.error(f"duplicate requirement {rid} should trace through its canonical parent, not own task/acceptance mappings")
            if req.get("scope") == "IN_SCOPE" and not linked_tasks:
                if self.require_baseline or self.plan.get("status") in {"BASELINED", "IN_PROGRESS", "COMPLETED"}:
                    self.error(f"in-scope requirement {rid} has no linked task")
                else:
                    self.warn(f"in-scope requirement {rid} has no task yet (draft plan)")
            if req.get("scope") == "IN_SCOPE" and not linked_acs:
                if self.require_baseline or self.plan.get("status") in {"BASELINED", "IN_PROGRESS", "COMPLETED"}:
                    self.error(f"in-scope requirement {rid} has no acceptance criterion")
                else:
                    self.warn(f"in-scope requirement {rid} has no acceptance criterion yet (draft plan)")
            if len(linked_tasks) != len(set(linked_tasks)):
                self.error(f"requirement {rid} contains duplicate task_ids")
            if len(linked_acs) != len(set(linked_acs)):
                self.error(f"requirement {rid} contains duplicate acceptance_criterion_ids")
            if req.get("scope") in {"UNRESOLVED", "DEFERRED_APPROVAL_REQUIRED"} and (self.require_baseline or self.plan.get("status") in {"BASELINED", "IN_PROGRESS", "COMPLETED"}):
                self.error(f"plan cannot be baselined while requirement {rid} remains {req.get('scope')}")

        if self.plan.get("schema_version") in {SCHEMA_VERSION, "1.1.0"}:
            for req in requirements:
                if req.get("scope") == "IN_SCOPE" and req.get("status") == "VERIFIED":
                    rid = req.get("requirement_id")
                    req_acs = set(req.get("acceptance_criterion_ids", []))
                    for criterion_id in sorted(req_acs):
                        supported = [
                            evidence for evidence in evidence_by_id.values()
                            if rid in evidence.get("requirement_ids", [])
                            and criterion_id in evidence.get("acceptance_criterion_ids", [])
                            and evidence.get("status") == "CURRENT"
                            and evidence.get("result") == "PASS"
                            and evidence.get("evidence_type") in {"FILE", "COMMAND_OUTPUT", "TEST_REPORT"}
                        ]
                        if not supported:
                            self.error(f"VERIFIED requirement {rid} has no CURRENT/PASS local evidence for acceptance criterion {criterion_id}")

        # Phase/task membership.
        phase_by_id = {p.get("phase_id"): p for p in phases}
        phase_graph: dict[str, set[str]] = defaultdict(set)
        phase_indegree = {pid: 0 for pid in phase_ids}
        for phase in phases:
            pid = phase.get("phase_id", "<missing>")
            if not str(phase.get("title", "")).strip() or not str(phase.get("objective", "")).strip():
                self.error(f"phase {pid} must define title and objective")
            listed = self._wp_list(phase)
            if not isinstance(listed, list):
                self.error(f"phase {pid} task_ids must be an array")
                listed = []
            for tid in listed:
                if tid not in task_ids:
                    self.error(f"phase {pid} references unknown task {tid}")
            phase_dependencies = phase.get("depends_on_phase_ids", [])
            if not isinstance(phase_dependencies, list):
                self.error(f"phase {pid} depends_on_phase_ids must be an array")
                phase_dependencies = []
            for dependency_id in phase_dependencies:
                if dependency_id == pid:
                    self.error(f"phase {pid} cannot depend on itself")
                elif dependency_id not in phase_ids:
                    self.error(f"phase {pid} depends on unknown phase {dependency_id}")
                else:
                    phase_graph[dependency_id].add(pid)
                    phase_indegree[pid] = phase_indegree.get(pid, 0) + 1

        # Task fields, acceptance IDs, reverse traceability and dependency graph.
        for task in tasks:
            tid = self._wp_id(task) or "<missing>"
            pid = task.get("phase_id")
            task_phase_map[tid] = pid
            if pid not in phase_ids:
                self.error(f"task {tid} references unknown phase {pid}")
            if task.get("status") not in TASK_STATUSES:
                self.error(f"task {tid} has invalid status")
            if task.get("status") == "DONE":
                required_acs = {ac.get("criterion_id") for ac in task.get("acceptance_criteria", []) if isinstance(ac, dict)}
                verified_acs = set(task.get("verified_acceptance_criterion_ids", []))
                if required_acs != verified_acs:
                    self.error(f"DONE task {tid} verified_acceptance_criterion_ids must exactly match its acceptance criteria")
                completion_refs = task.get("completion_evidence_refs", [])
                if not completion_refs:
                    self.error(f"DONE task {tid} must include completion_evidence_refs")
                elif self.plan.get("schema_version") in {SCHEMA_VERSION, "1.1.0"}:
                    for evidence_id in completion_refs:
                        evidence = evidence_by_id.get(evidence_id)
                        if not evidence:
                            self.error(f"DONE task {tid} references unknown completion evidence {evidence_id}")
                            continue
                        if tid not in self._wp_list(evidence):
                            self.error(f"completion evidence {evidence_id} is not linked to task {tid}")
                        if evidence.get("status") != "CURRENT" or evidence.get("result") != "PASS":
                            self.error(f"DONE task {tid} evidence {evidence_id} is not CURRENT/PASS")
                        elif evidence.get("evidence_type") not in {"FILE", "COMMAND_OUTPUT", "TEST_REPORT"}:
                            self.error(f"DONE task {tid} evidence {evidence_id} must resolve to a local verifiable artifact")
                    for criterion_id in required_acs:
                        supported = [e for eid, e in evidence_by_id.items() if eid in completion_refs and tid in self._wp_list(e) and criterion_id in e.get("acceptance_criterion_ids", []) and e.get("status") == "CURRENT" and e.get("result") == "PASS" and e.get("evidence_type") in {"FILE", "COMMAND_OUTPUT", "TEST_REPORT"}]
                        if not supported:
                            self.error(f"DONE task {tid} has no referenced CURRENT/PASS evidence for acceptance criterion {criterion_id}")
            if task.get("parallel_classification") not in PARALLEL_CLASSES:
                self.error(f"task {tid} has invalid parallel_classification")
            if task.get("parallel_classification") == "PARALLEL_CONDITIONAL" and not task.get("parallel_conditions"):
                self.error(f"conditional parallel task {tid} must list parallel_conditions")
            if not str(task.get("problem", "")).strip() or not str(task.get("objective", "")).strip():
                self.error(f"task {tid} must define problem and objective")
            owner_role = task.get("owner_role")
            if isinstance(owner_role, str) and ("/" in owner_role or "," in owner_role):
                self.error(f"task {tid} owner_role {owner_role!r} must specify a single primary owner, not compound roles")
            if len(tasks) > 3:
                for boundary_field in ("exclusions", "inputs", "prerequisites", "completion_condition"):
                    if not task.get(boundary_field):
                        self.warn(f"task {tid} is missing recommended boundary/readiness field {boundary_field}")
                effort = task.get("effort")
                if isinstance(effort, dict) and not effort.get("estimated_range"):
                    self.warn(f"task {tid} effort lacks numeric/relative estimated_range")
            scope = task.get("scope")
            if not isinstance(scope, dict) or not isinstance(scope.get("included"), list) or not isinstance(scope.get("excluded"), list):
                self.error(f"task {tid} scope must contain included and excluded arrays")
            task_reqs = task.get("requirement_ids", [])
            if not isinstance(task_reqs, list) or not task_reqs:
                self.error(f"task {tid} must link at least one requirement (including an ENABLER requirement when appropriate)")
                task_reqs = []
            task_req_map[tid] = set(task_reqs)
            known_risk_ids = {r.get("risk_id") for r in self.plan.get("risks", []) if isinstance(r, dict)}
            for risk_id in task.get("risk_ids", []):
                if risk_id not in known_risk_ids:
                    self.error(f"task {tid} references unknown risk {risk_id}")
            for rid in task_reqs:
                if rid not in req_ids:
                    self.error(f"task {tid} references unknown requirement {rid}")
                elif requirement_by_id[rid].get("scope") != "IN_SCOPE":
                    self.error(f"task {tid} may only implement IN_SCOPE requirements; {rid} is {requirement_by_id[rid].get('scope')}")
                elif tid not in (self._wp_list(requirement_by_id[rid]) or []):
                    self.error(f"traceability is not bidirectional: task {tid} links {rid}, but the requirement does not list the task")

            acs = task.get("acceptance_criteria", [])
            if not isinstance(acs, list) or not acs:
                if self.require_baseline or self.plan.get("status") in {"BASELINED", "IN_PROGRESS", "COMPLETED"}:
                    self.error(f"task {tid} must have at least one acceptance criterion")
                else:
                    self.warn(f"task {tid} has no acceptance criteria yet")
                acs = []
            for ac in acs:
                if not isinstance(ac, dict):
                    self.error(f"task {tid} has a non-object acceptance criterion")
                    continue
                aid = ac.get("criterion_id")
                if not isinstance(aid, str) or not ID_PATTERNS["criterion_id"].match(aid):
                    self.error(f"task {tid} has invalid acceptance criterion id {aid!r}")
                    continue
                if aid in criterion_owner:
                    self.error(f"duplicate acceptance criterion id {aid}")
                criterion_owner[aid] = tid
                ac_reqs = ac.get("requirement_ids", [])
                if not isinstance(ac_reqs, list) or not ac_reqs:
                    self.error(f"acceptance criterion {aid} must link to requirement_ids")
                    ac_reqs = []
                criterion_req_map[aid] = set(ac_reqs)
                for rid in ac_reqs:
                    if rid not in req_ids:
                        self.error(f"acceptance criterion {aid} references unknown requirement {rid}")
                    elif rid not in task_req_map.get(tid, set()):
                        self.error(f"acceptance criterion {aid} links requirement {rid} not linked by task {tid}")
                    elif aid not in (requirement_by_id[rid].get("acceptance_criterion_ids") or []):
                        self.error(f"traceability is not bidirectional: {rid} does not list acceptance criterion {aid}")
                if not ac.get("verification_method") or not ac.get("expected_evidence"):
                    self.error(f"acceptance criterion {aid} needs verification_method and expected_evidence")
                stmt_text = str(ac.get("statement", ""))
                if "عندما يتحقق التالي:" in stmt_text:
                    self.error(f"acceptance criterion {aid} uses boilerplate template text; provide a task-specific observable condition")

            dependencies = task.get("depends_on", [])
            if not isinstance(dependencies, list):
                self.error(f"task {tid} depends_on must be an array")
                dependencies = []
            for dependency in dependencies:
                if not isinstance(dependency, dict):
                    self.error(f"task {tid} dependency entries must be objects with task_id/type/reason/completion_condition")
                    continue
                dependency_id = self._wp_id(dependency)
                if dependency_id == tid:
                    self.error(f"task {tid} cannot depend on itself")
                elif dependency_id not in task_ids:
                    self.error(f"task {tid} depends on unknown task {dependency_id}")
                else:
                    graph[dependency_id].add(tid)
                    indegree[tid] = indegree.get(tid, 0) + 1
                if dependency.get("type") not in {"TECHNICAL", "CONTRACT", "DATA", "INTEGRATION", "SECURITY", "APPROVAL", "RESOURCE"}:
                    self.error(f"task {tid} dependency {dependency_id} has invalid type")
                if not dependency.get("reason") or not dependency.get("completion_condition"):
                    self.error(f"task {tid} dependency {dependency_id} must include reason and completion_condition")

        # Cross-task quality checks: prevent identical boilerplate ACs, generic owned_paths, and untriggered open questions.
        if len(tasks) > 3:
            ac_pair_tasks: dict[tuple[str, str], set[str]] = defaultdict(set)
            all_owned = set()
            for t in tasks:
                tid_cur = self._wp_id(t) or ""
                for p in t.get("owned_paths", []):
                    all_owned.add(p)
                for ac in t.get("acceptance_criteria", []):
                    if isinstance(ac, dict):
                        pair = (str(ac.get("verification_method", "")).strip(), str(ac.get("expected_evidence", "")).strip())
                        if pair[0] and pair[1]:
                            ac_pair_tasks[pair].add(tid_cur)
            for pair, tids in ac_pair_tasks.items():
                if len(tids) >= 3:
                    self.error(f"identical boilerplate verification_method/expected_evidence reused across {len(tids)} tasks ({', '.join(sorted(tids)[:5])}); each task AC must be specific")
            if len(all_owned) <= 1 and len(tasks) > 3:
                self.warn("all tasks share a single generic owned_paths entry; assign task-specific output paths before execution")
        for oq in self.plan.get("open_questions", []):
            if isinstance(oq, dict) and oq.get("status") == "OPEN" and not oq.get("decision_trigger"):
                self.warn(f"open question {oq.get('question_id', '<unknown>')} lacks decision_trigger")

        # Parent/child requirement links must be valid and acyclic.
        parent_graph: dict[str, set[str]] = defaultdict(set)
        parent_indegree = {rid: 0 for rid in req_ids}
        for req in requirements:
            rid = req.get("requirement_id")
            parent_id = req.get("parent_requirement_id")
            if parent_id:
                if parent_id == rid:
                    self.error(f"requirement {rid} cannot be its own parent")
                elif parent_id in req_ids:
                    parent_graph[parent_id].add(rid)
                    parent_indegree[rid] = parent_indegree.get(rid, 0) + 1
        parent_queue = deque([rid for rid in req_ids if parent_indegree.get(rid, 0) == 0])
        parent_visited = 0
        while parent_queue:
            current_req = parent_queue.popleft()
            parent_visited += 1
            for child_req in parent_graph.get(current_req, set()):
                parent_indegree[child_req] -= 1
                if parent_indegree[child_req] == 0:
                    parent_queue.append(child_req)
        if parent_visited != len(req_ids):
            self.error("requirement parent/child links contain a cycle")

        if self.plan.get("schema_version") in {SCHEMA_VERSION, "1.1.0"}:
            for evidence_id, evidence in evidence_by_id.items():
                for rid in evidence.get("requirement_ids", []):
                    if rid not in req_ids:
                        self.error(f"evidence {evidence_id} references unknown requirement {rid}")
                for tid in self._wp_list(evidence):
                    if tid not in task_ids:
                        self.error(f"evidence {evidence_id} references unknown task {tid}")
                for aid in evidence.get("acceptance_criterion_ids", []):
                    if aid not in criterion_owner:
                        self.error(f"evidence {evidence_id} references unknown acceptance criterion {aid}")
                for gid in evidence.get("planning_gate_ids", []):
                    if gid not in READINESS_GATE_IDS:
                        self.error(f"evidence {evidence_id} references unknown planning gate {gid}")
                if evidence.get("acceptance_criterion_ids") and not self._wp_list(evidence):
                    self.error(f"acceptance evidence {evidence_id} must be linked to at least one task")
                for aid in evidence.get("acceptance_criterion_ids", []):
                    owner = criterion_owner.get(aid)
                    if owner and owner not in self._wp_list(evidence):
                        self.error(f"acceptance evidence {evidence_id} must link to owning task {owner} for {aid}")

        # Requirement -> task links must also point back from the task.
        for req in requirements:
            rid = req.get("requirement_id", "<missing>")
            for tid in self._wp_list(req) if isinstance(self._wp_list(req), list) else []:
                if tid in task_req_map and rid not in task_req_map[tid]:
                    self.error(f"traceability is not bidirectional: requirement {rid} lists task {tid}, but the task does not list the requirement")
            for aid in req.get("acceptance_criterion_ids", []) if isinstance(req.get("acceptance_criterion_ids", []), list) else []:
                if aid not in criterion_owner:
                    self.error(f"requirement {rid} references unknown acceptance criterion {aid}")
                elif rid not in criterion_req_map.get(aid, set()):
                    self.error(f"requirement {rid} lists {aid}, but that criterion does not link back to it")

        # Phase task lists must exactly match task.phase_id membership.
        for phase in phases:
            pid = phase.get("phase_id")
            listed = set(self._wp_list(phase)) if isinstance(self._wp_list(phase), list) else set()
            actual = {tid for tid, task_pid in task_phase_map.items() if task_pid == pid}
            if listed != actual:
                self.error(f"phase {pid} task_ids mismatch; listed={sorted(listed)}, actual={sorted(actual)}")

        # Phase dependency graph must also be acyclic. A phase dependency is a full phase gate.
        phase_queue = deque([pid for pid in phase_ids if phase_indegree.get(pid, 0) == 0])
        phase_visited = 0
        while phase_queue:
            current_phase = phase_queue.popleft()
            phase_visited += 1
            for child_phase in phase_graph.get(current_phase, set()):
                phase_indegree[child_phase] -= 1
                if phase_indegree[child_phase] == 0:
                    phase_queue.append(child_phase)
        if phase_visited != len(phase_ids):
            cyclic_phases = sorted(pid for pid, deg in phase_indegree.items() if deg > 0)
            self.error(f"phase dependency graph contains a cycle involving: {', '.join(cyclic_phases)}")

        # Dependency graph must be acyclic.
        queue = deque([tid for tid in task_ids if indegree.get(tid, 0) == 0])
        visited = 0
        topo_order: list[str] = []
        while queue:
            current = queue.popleft()
            topo_order.append(current)
            visited += 1
            for child in graph.get(current, set()):
                indegree[child] -= 1
                if indegree[child] == 0:
                    queue.append(child)
        if visited != len(task_ids):
            cyclic = sorted(tid for tid, deg in indegree.items() if deg > 0)
            self.error(f"dependency graph contains a cycle involving: {', '.join(cyclic)}")

        # Schedule waves: exactly one wave per active task in baseline; dependency order is respected.
        wave_position: dict[str, int] = {}
        task_to_wave: dict[str, str] = {}
        for index, wave in enumerate(waves):
            wid = wave.get("wave_id", f"wave-index-{index}")
            mode = wave.get("execution_mode")
            members = self._wp_list(wave)
            if not isinstance(members, list) or not members:
                self.error(f"wave {wid} must contain at least one task")
                continue
            if mode not in {"SINGLE", "PARALLEL"}:
                self.error(f"wave {wid} has invalid execution_mode")
                if mode == "SINGLE" and len(members) != 1:
                    self.error(f"wave {wid} in SINGLE mode must contain exactly one task")
            if mode == "SINGLE" and wave.get("max_concurrency") not in (None, 1):
                self.error(f"wave {wid} in SINGLE mode cannot set max_concurrency={wave.get('max_concurrency')}")
            if mode == "PARALLEL" and len(members) < 2:
                self.error(f"wave {wid} in PARALLEL mode must contain at least two tasks")
            if mode == "PARALLEL" and wave.get("max_concurrency") is not None and wave.get("max_concurrency") < 2:
                self.error(f"wave {wid} in PARALLEL mode must have max_concurrency >= 2")
            if mode == "PARALLEL":
                assessment = wave.get("parallel_assessment")
                if not isinstance(assessment, dict) or assessment.get("status") != "REVIEWED":
                    self.error(f"parallel wave {wid} requires parallel_assessment.status='REVIEWED'")
                else:
                    required_domains = {"paths", "modules", "contracts", "data", "configuration", "shared_resources", "integration"}
                    reviewed = set(assessment.get("reviewed_domains", []))
                    missing = sorted(required_domains - reviewed)
                    if missing:
                        self.error(f"parallel wave {wid} missing reviewed domains: {', '.join(missing)}")
                    if not assessment.get("conflict_resolution"):
                        self.error(f"parallel wave {wid} must document conflict_resolution")
                if not wave.get("integration_owner"):
                    self.error(f"parallel wave {wid} must define integration_owner")
            for tid in members:
                if tid not in task_ids:
                    self.error(f"wave {wid} references unknown task {tid}")
                    continue
                if tid in task_to_wave:
                    self.error(f"task {tid} appears in more than one schedule wave")
                task_to_wave[tid] = wid
                wave_position[tid] = index
                task = next((t for t in tasks if self._wp_id(t) == tid), {})
                if mode == "PARALLEL" and task.get("parallel_classification") not in {"PARALLEL_CANDIDATE", "PARALLEL_CONDITIONAL"}:
                    self.error(f"task {tid} is not classified as a parallel candidate but appears in parallel wave {wid}")
                if mode == "PARALLEL" and task.get("parallel_classification") == "PARALLEL_CONDITIONAL" and not task.get("parallel_conditions"):
                    self.error(f"conditional parallel task {tid} must list explicit parallel_conditions")
            if mode == "PARALLEL":
                wave_owned: list[tuple[str, str]] = []
                for tid in members:
                    t_obj = next((t for t in tasks if self._wp_id(t) == tid), {})
                    for opath in t_obj.get("owned_paths", []):
                        norm = opath.strip().rstrip("/")
                        if norm:
                            wave_owned.append((tid, norm))
                for i in range(len(wave_owned)):
                    t1, p1 = wave_owned[i]
                    for j in range(i + 1, len(wave_owned)):
                        t2, p2 = wave_owned[j]
                        if t1 != t2 and (p1 == p2 or p1.startswith(p2 + "/") or p2.startswith(p1 + "/")):
                            self.error(f"parallel wave {wid} has overlapping owned_paths between {t1} ({p1}) and {t2} ({p2})")

        for task in tasks:
            tid = self._wp_id(task)
            for dependency in task.get("depends_on", []) if isinstance(task.get("depends_on", []), list) else []:
                if not isinstance(dependency, dict):
                    continue
                dependency_id = self._wp_id(dependency)
                if dependency_id in wave_position and tid in wave_position and wave_position[dependency_id] >= wave_position[tid]:
                    self.error(f"schedule order violation: {tid} is scheduled no later than prerequisite {dependency_id}")

        # A full phase gate requires all tasks in the predecessor phase to finish in earlier waves.
        for phase in phases:
            phase_id = phase.get("phase_id")
            current_task_positions = [wave_position[tid] for tid in self._wp_list(phase) if tid in wave_position]
            if not current_task_positions:
                continue
            earliest_current = min(current_task_positions)
            for prerequisite_phase in phase.get("depends_on_phase_ids", []) if isinstance(phase.get("depends_on_phase_ids", []), list) else []:
                prerequisite = phase_by_id.get(prerequisite_phase, {})
                prerequisite_positions = [wave_position[tid] for tid in self._wp_list(prerequisite) if tid in wave_position]
                if prerequisite_positions and max(prerequisite_positions) >= earliest_current:
                    self.error(f"phase schedule violation: {phase_id} starts before prerequisite phase {prerequisite_phase} is complete")

        if self.require_baseline or self.plan.get("status") in {"BASELINED", "IN_PROGRESS", "COMPLETED"}:
            if not sources:
                self.error("a baselined plan must contain at least one source")
            if not requirements:
                self.error("a baselined plan must contain at least one requirement")
            if not phases or not tasks:
                self.error("a baselined plan must contain at least one phase and one task")
            for task in tasks:
                if task.get("status") != "CANCELLED" and self._wp_id(task) not in task_to_wave:
                    self.error(f"active work package {self._wp_id(task)} is not assigned to exactly one schedule wave")
            for req in requirements:
                if req.get("scope") == "IN_SCOPE":
                    active_links = [tid for tid in self._wp_list(req) if tid in task_ids and next((t.get("status") for t in tasks if self._wp_id(t) == tid), None) != "CANCELLED"]
                    if not active_links:
                        self.error(f"in-scope requirement {req.get('requirement_id')} has no active implementation task")
                    for tid in self._wp_list(req):
                        if tid not in task_ids:
                            self.error(f"in-scope requirement {req.get('requirement_id')} has invalid task mapping {tid}")
            # A source left partially/not reviewed can invalidate completeness; warn rather than infer the missing content.
            for source in sources:
                if source.get("review_status") != "REVIEWED":
                    self.error(f"source {source.get('source_id')} is not fully reviewed; baseline blocked")

        if self.plan.get("status") == "COMPLETED":
            for req in requirements:
                if req.get("scope") == "IN_SCOPE" and req.get("status") != "VERIFIED":
                    self.error(f"completed plan contains unverified in-scope requirement {req.get('requirement_id')}")
            for task in tasks:
                if task.get("status") not in {"DONE", "CANCELLED"}:
                    self.error(f"completed plan contains unfinished task {task.get('task_id')}")

        self._validate_source_section_coverage(sources, req_ids)
        self._validate_gaps(task_ids, req_ids)
        self._validate_resource_capacity(waves, tasks)

        return self.errors, self.warnings

    def _validate_source_section_coverage(self, sources: list[dict[str, Any]], req_ids: set[str]) -> None:
        """FIX-005: Verify source section coverage manifests when present."""
        for src in sources:
            cov = src.get("section_coverage")
            if not isinstance(cov, list):
                continue
            sid = src.get("source_id", "<unknown>")
            for sec in cov:
                if not isinstance(sec, dict):
                    continue
                sec_id = sec.get("section_id", "<unknown>")
                disp = sec.get("disposition")
                if disp == "MAPPED":
                    rids = sec.get("requirement_ids") or []
                    if not rids:
                        self.error(f"source {sid} section {sec_id} is MAPPED but lists no requirement_ids")
                    for rid in rids:
                        if rid not in req_ids:
                            self.error(f"source {sid} section {sec_id} references unknown requirement {rid}")
                elif disp in {"INFORMATIONAL_ONLY", "OUT_OF_SCOPE", "DUPLICATE"}:
                    if not str(sec.get("rationale") or "").strip():
                        self.error(f"source {sid} section {sec_id} with disposition {disp} requires a rationale")

    def _validate_gaps(self, task_ids: set[str], req_ids: set[str]) -> None:
        """FIX-006: Audit gap coverage and symmetric overlapping_gaps links."""
        gaps = self.plan.get("gaps")
        if not isinstance(gaps, list):
            return
        gap_map = {g.get("gap_id"): g for g in gaps if isinstance(g, dict) and g.get("gap_id")}
        for gid, g in gap_map.items():
            sev = g.get("severity")
            status = g.get("status")
            res_wps = g.get("resolution_work_packages") or []
            for rid in g.get("related_requirements") or []:
                if rid not in req_ids:
                    self.error(f"gap {gid} references unknown requirement {rid}")
            for tid in res_wps:
                if tid not in task_ids:
                    self.error(f"gap {gid} references unknown resolution work package {tid}")
            if sev in {"CRITICAL", "BLOCKING"} and status != "DEFERRED_APPROVED" and not res_wps:
                self.error(f"{sev} gap {gid} must have resolution_work_packages or DEFERRED_APPROVED status")
            if status == "DEFERRED_APPROVED" and not str(g.get("deferral_rationale") or "").strip():
                self.error(f"gap {gid} with DEFERRED_APPROVED status requires deferral_rationale")
            for ogid in g.get("overlapping_gaps") or []:
                if ogid not in gap_map:
                    self.error(f"gap {gid} references unknown overlapping gap {ogid}")
                elif gid not in (gap_map[ogid].get("overlapping_gaps") or []):
                    self.error(f"overlapping_gaps link between {gid} and {ogid} is not symmetric")

    def _validate_resource_capacity(self, waves: list[dict[str, Any]], tasks: list[dict[str, Any]]) -> None:
        """FIX-007: Detect owner over-allocation across parallel/multi-task schedule waves."""
        cap = self.plan.get("resource_capacity")
        if not isinstance(cap, dict):
            return
        task_by_id = {self._wp_id(t): t for t in tasks if self._wp_id(t)}
        for wave in waves:
            wid = wave.get("wave_id", "<unknown>")
            owner_counts: dict[str, int] = defaultdict(int)
            for tid in self._wp_list(wave):
                t = task_by_id.get(tid, {})
                owner = t.get("owner") or t.get("responsible_role")
                if isinstance(owner, str) and owner in cap:
                    owner_counts[owner] += 1
            for owner, count in owner_counts.items():
                max_conc = (cap[owner] or {}).get("max_concurrent_tasks")
                if isinstance(max_conc, int) and count > max_conc:
                    self.error(f"wave {wid} over-allocates {owner}: {count} concurrent tasks exceed max_concurrent_tasks={max_conc}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path, help="path to execution-plan.json")
    parser.add_argument("--require-baseline", action="store_true", help="apply baseline completeness checks even when status is DRAFT")
    parser.add_argument("--evidence-root", type=Path, help="root directory for relative evidence artifact locators (default: manifest directory)")
    args = parser.parse_args()

    try:
        with args.manifest.open("r", encoding="utf-8") as handle:
            plan = json.load(handle)
    except FileNotFoundError:
        print(f"ERROR: file not found: {args.manifest}", file=sys.stderr)
        return 2
    except json.JSONDecodeError as exc:
        print(f"ERROR: invalid JSON at line {exc.lineno}, column {exc.colno}: {exc.msg}", file=sys.stderr)
        return 2
    except OSError as exc:
        print(f"ERROR: cannot read {args.manifest}: {exc}", file=sys.stderr)
        return 2

    if not isinstance(plan, dict):
        print("ERROR: manifest root must be a JSON object", file=sys.stderr)
        return 2

    root = Path(__file__).resolve().parents[2]
    schema_errors = validate_manifest_schema(plan, root)
    if schema_errors:
        for error in schema_errors:
            print(f"ERROR: {error}")
        print(f"FAILED: {len(schema_errors)} JSON Schema error(s)")
        return 1
    validator = PlanValidator(plan, require_baseline=args.require_baseline)
    errors, warnings = validator.validate()
    if plan.get("schema_version") == SCHEMA_VERSION:
        validator.validate_evidence_files(validator.validate_evidence_registry(), args.evidence_root or args.manifest.parent)
    for warning in warnings:
        print(f"WARNING: {warning}")
    for error in errors:
        print(f"ERROR: {error}")
    if errors:
        print(f"FAILED: {len(errors)} error(s), {len(warnings)} warning(s)")
        return 1
    print(f"PASS: manifest structure and semantic checks passed ({len(warnings)} warning(s))")
    if warnings:
        print("NOTE: warnings are not baseline approval; review source coverage and planning quality manually.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
