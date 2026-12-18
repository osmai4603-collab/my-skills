#!/usr/bin/env python3
"""Dependency-free semantic validator for an execution-plan JSON manifest.

Usage:
  python3 validation/validate_plan.py path/to/execution-plan.json
  python3 validation/validate_plan.py path/to/execution-plan.json --require-baseline

The validator checks structural references, requirement traceability, DAG integrity,
phase/task consistency, and schedule-wave ordering. It does not judge whether a
requirement is correct or whether actual parallel execution is safe.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import defaultdict, deque
from pathlib import Path
from typing import Any

SCHEMA_VERSION = "1.0.0"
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
    "task_id": re.compile(r"^P[0-9]+-[0-9]{2,}$"),
    "criterion_id": re.compile(r"^AC-[0-9]{3,}$"),
    "wave_id": re.compile(r"^WAVE-[0-9]{3,}$"),
}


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
        required = [
            "schema_version", "plan_id", "plan_version", "title", "status",
            "sources", "requirements", "phases", "tasks", "schedule_waves",
            "decisions", "assumptions", "open_questions", "risks", "change_log",
        ]
        for field in required:
            if field not in self.plan:
                self.error(f"missing top-level field '{field}'")
        if self.plan.get("schema_version") != SCHEMA_VERSION:
            self.error(f"schema_version must be '{SCHEMA_VERSION}'")
        if self.plan.get("status") not in PLAN_STATUSES:
            self.error(f"invalid plan status: {self.plan.get('status')!r}")
        if not isinstance(self.plan.get("plan_id"), str) or not re.match(r"^PLAN-[A-Z0-9_-]+$", self.plan.get("plan_id", "")):
            self.error("plan_id must match PLAN-<UPPERCASE_SLUG>")
        for field in ("sources", "requirements", "phases", "tasks", "schedule_waves", "decisions", "assumptions", "open_questions", "risks", "change_log"):
            self._require_array(field)

    def validate(self) -> tuple[list[str], list[str]]:
        self.validate_top_level()
        sources = self._require_array("sources")
        requirements = self._require_array("requirements")
        phases = self._require_array("phases")
        tasks = self._require_array("tasks")
        waves = self._require_array("schedule_waves")

        source_ids = self._unique_ids(sources, "source_id", "sources")
        req_ids = self._unique_ids(requirements, "requirement_id", "requirements")
        phase_ids = self._unique_ids(phases, "phase_id", "phases")
        task_ids = self._unique_ids(tasks, "task_id", "tasks")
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
            linked_tasks = req.get("task_ids", [])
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
            if req.get("scope") in {"UNRESOLVED", "DEFERRED_APPROVAL_REQUIRED"} and self.plan.get("status") in {"BASELINED", "IN_PROGRESS", "COMPLETED"}:
                self.error(f"plan cannot be baselined while requirement {rid} remains {req.get('scope')}")

        # Phase/task membership.
        phase_by_id = {p.get("phase_id"): p for p in phases}
        phase_graph: dict[str, set[str]] = defaultdict(set)
        phase_indegree = {pid: 0 for pid in phase_ids}
        for phase in phases:
            pid = phase.get("phase_id", "<missing>")
            if not str(phase.get("title", "")).strip() or not str(phase.get("objective", "")).strip():
                self.error(f"phase {pid} must define title and objective")
            listed = phase.get("task_ids", [])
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
            tid = task.get("task_id", "<missing>")
            pid = task.get("phase_id")
            task_phase_map[tid] = pid
            if pid not in phase_ids:
                self.error(f"task {tid} references unknown phase {pid}")
            if task.get("status") not in TASK_STATUSES:
                self.error(f"task {tid} has invalid status")
            if task.get("status") == "DONE":
                required_acs = {ac.get("criterion_id") for ac in task.get("acceptance_criteria", []) if isinstance(ac, dict)}
                verified_acs = set(task.get("verified_acceptance_criterion_ids", []))
                if not required_acs.issubset(verified_acs):
                    self.error(f"DONE task {tid} must list every verified acceptance criterion")
                if not task.get("completion_evidence_refs"):
                    self.error(f"DONE task {tid} must include completion_evidence_refs")
            if task.get("parallel_classification") not in PARALLEL_CLASSES:
                self.error(f"task {tid} has invalid parallel_classification")
            if task.get("parallel_classification") == "PARALLEL_CONDITIONAL" and not task.get("parallel_conditions"):
                self.error(f"conditional parallel task {tid} must list parallel_conditions")
            if not str(task.get("problem", "")).strip() or not str(task.get("objective", "")).strip():
                self.error(f"task {tid} must define problem and objective")
            scope = task.get("scope")
            if not isinstance(scope, dict) or not isinstance(scope.get("included"), list) or not isinstance(scope.get("excluded"), list):
                self.error(f"task {tid} scope must contain included and excluded arrays")
            task_reqs = task.get("requirement_ids", [])
            if not isinstance(task_reqs, list) or not task_reqs:
                self.error(f"task {tid} must link at least one requirement (including an ENABLER requirement when appropriate)")
                task_reqs = []
            task_req_map[tid] = set(task_reqs)
            for rid in task_reqs:
                if rid not in req_ids:
                    self.error(f"task {tid} references unknown requirement {rid}")
                elif requirement_by_id[rid].get("scope") != "IN_SCOPE":
                    self.error(f"task {tid} may only implement IN_SCOPE requirements; {rid} is {requirement_by_id[rid].get('scope')}")
                elif tid not in (requirement_by_id[rid].get("task_ids") or []):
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

            dependencies = task.get("depends_on", [])
            if not isinstance(dependencies, list):
                self.error(f"task {tid} depends_on must be an array")
                dependencies = []
            for dependency in dependencies:
                if not isinstance(dependency, dict):
                    self.error(f"task {tid} dependency entries must be objects with task_id/type/reason/completion_condition")
                    continue
                dependency_id = dependency.get("task_id")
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

        # Requirement -> task links must also point back from the task.
        for req in requirements:
            rid = req.get("requirement_id", "<missing>")
            for tid in req.get("task_ids", []) if isinstance(req.get("task_ids", []), list) else []:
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
            listed = set(phase.get("task_ids", [])) if isinstance(phase.get("task_ids", []), list) else set()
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
            members = wave.get("task_ids", [])
            if not isinstance(members, list) or not members:
                self.error(f"wave {wid} must contain at least one task")
                continue
            if mode not in {"SINGLE", "PARALLEL"}:
                self.error(f"wave {wid} has invalid execution_mode")
            if mode == "SINGLE" and len(members) != 1:
                self.error(f"wave {wid} in SINGLE mode must contain exactly one task")
            if mode == "PARALLEL" and len(members) < 2:
                self.error(f"wave {wid} in PARALLEL mode must contain at least two tasks")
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
                task = next((t for t in tasks if t.get("task_id") == tid), {})
                if mode == "PARALLEL" and task.get("parallel_classification") not in {"PARALLEL_CANDIDATE", "PARALLEL_CONDITIONAL"}:
                    self.error(f"task {tid} is not classified as a parallel candidate but appears in parallel wave {wid}")
                if mode == "PARALLEL" and task.get("parallel_classification") == "PARALLEL_CONDITIONAL" and not task.get("parallel_conditions"):
                    self.error(f"conditional parallel task {tid} must list explicit parallel_conditions")

        for task in tasks:
            tid = task.get("task_id")
            for dependency in task.get("depends_on", []) if isinstance(task.get("depends_on", []), list) else []:
                if not isinstance(dependency, dict):
                    continue
                dependency_id = dependency.get("task_id")
                if dependency_id in wave_position and tid in wave_position and wave_position[dependency_id] >= wave_position[tid]:
                    self.error(f"schedule order violation: {tid} is scheduled no later than prerequisite {dependency_id}")

        # A full phase gate requires all tasks in the predecessor phase to finish in earlier waves.
        for phase in phases:
            phase_id = phase.get("phase_id")
            current_task_positions = [wave_position[tid] for tid in phase.get("task_ids", []) if tid in wave_position]
            if not current_task_positions:
                continue
            earliest_current = min(current_task_positions)
            for prerequisite_phase in phase.get("depends_on_phase_ids", []) if isinstance(phase.get("depends_on_phase_ids", []), list) else []:
                prerequisite = phase_by_id.get(prerequisite_phase, {})
                prerequisite_positions = [wave_position[tid] for tid in prerequisite.get("task_ids", []) if tid in wave_position]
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
                if task.get("status") != "CANCELLED" and task.get("task_id") not in task_to_wave:
                    self.error(f"active task {task.get('task_id')} is not assigned to exactly one schedule wave")
            for req in requirements:
                if req.get("scope") == "IN_SCOPE":
                    active_links = [tid for tid in req.get("task_ids", []) if tid in task_ids and next((t.get("status") for t in tasks if t.get("task_id") == tid), None) != "CANCELLED"]
                    if not active_links:
                        self.error(f"in-scope requirement {req.get('requirement_id')} has no active implementation task")
                    for tid in req.get("task_ids", []):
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

        return self.errors, self.warnings


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path, help="path to execution-plan.json")
    parser.add_argument("--require-baseline", action="store_true", help="apply baseline completeness checks even when status is DRAFT")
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

    validator = PlanValidator(plan, require_baseline=args.require_baseline)
    errors, warnings = validator.validate()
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
