#!/usr/bin/env python3
"""Lifecycle state machine, change impact analysis, progress/variance control, and post-execution review (FIX-008, FIX-009, FIX-010, FIX-015)."""
from __future__ import annotations

import argparse
import json
import sys
from collections import defaultdict, deque
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

LIFECYCLE_STAGES = [
    "PLAN_INITIATION",
    "PLAN_ENGINEERING",
    "PLAN_REVIEW_AND_APPROVAL",
    "EXECUTION_PREPARATION",
    "EXECUTION_MANAGEMENT",
    "PROGRESS_AND_VARIANCE_CONTROL",
    "ACCEPTANCE_AND_CLOSURE",
    "POST_EXECUTION_REVIEW",
]

STAGE_INDEX = {stage: idx for idx, stage in enumerate(LIFECYCLE_STAGES)}


def validate_lifecycle_transition(
    current_stage: str,
    target_stage: str,
    plan: dict[str, Any],
) -> list[str]:
    """FIX-010: Enforce ordered 8-stage plan lifecycle transitions and exit conditions."""
    errors: list[str] = []
    if current_stage not in STAGE_INDEX:
        return [f"unknown current lifecycle stage: {current_stage!r}"]
    if target_stage not in STAGE_INDEX:
        return [f"unknown target lifecycle stage: {target_stage!r}"]

    cur_idx = STAGE_INDEX[current_stage]
    tgt_idx = STAGE_INDEX[target_stage]
    if tgt_idx > cur_idx + 1:
        errors.append(
            f"cannot skip lifecycle stages from {current_stage} directly to {target_stage}"
        )
    if tgt_idx == cur_idx:
        return errors

    # Exit condition checks when advancing forward
    if tgt_idx > STAGE_INDEX["PLAN_INITIATION"] and not plan.get("sources"):
        errors.append("cannot leave PLAN_INITIATION without at least one registered source")
    if tgt_idx > STAGE_INDEX["PLAN_ENGINEERING"]:
        if not plan.get("requirements") or not plan.get("work_packages"):
            errors.append("cannot leave PLAN_ENGINEERING without requirements and work_packages")
    if tgt_idx > STAGE_INDEX["PLAN_REVIEW_AND_APPROVAL"]:
        if plan.get("status") not in {"BASELINED", "IN_PROGRESS", "COMPLETED"}:
            errors.append("cannot enter EXECUTION_PREPARATION before plan status is BASELINED")
    if tgt_idx >= STAGE_INDEX["ACCEPTANCE_AND_CLOSURE"]:
        unfinished = [
            wp.get("work_package_id")
            for wp in plan.get("work_packages", [])
            if isinstance(wp, dict) and wp.get("status") not in {"DONE", "CANCELLED"}
        ]
        if unfinished:
            errors.append(f"cannot enter ACCEPTANCE_AND_CLOSURE with unfinished work packages: {', '.join(unfinished)}")
    if tgt_idx == STAGE_INDEX["POST_EXECUTION_REVIEW"]:
        if plan.get("status") != "COMPLETED":
            errors.append("cannot enter POST_EXECUTION_REVIEW before plan status is COMPLETED")
    return errors


def analyze_change_impact(
    plan: dict[str, Any],
    changed_req_ids: list[str] | None = None,
    changed_wp_ids: list[str] | None = None,
    apply_stale: bool = False,
) -> dict[str, Any]:
    """FIX-009: Traverse dependency graph to find all impacted tasks, ACs, and evidence."""
    req_set = set(changed_req_ids or [])
    seed_wps = set(changed_wp_ids or [])

    wps = [wp for wp in plan.get("work_packages", []) if isinstance(wp, dict)]
    wp_map = {wp.get("work_package_id"): wp for wp in wps if wp.get("work_package_id")}

    graph: dict[str, list[str]] = defaultdict(list)
    for wp in wps:
        wid = wp.get("work_package_id")
        if not wid:
            continue
        if req_set & set(wp.get("requirement_ids", [])):
            seed_wps.add(wid)
        for dep in wp.get("depends_on", []):
            if isinstance(dep, dict) and dep.get("work_package_id") in wp_map:
                graph[dep["work_package_id"]].append(wid)

    impacted_wps: set[str] = set()
    queue = deque(sorted(seed_wps & set(wp_map)))
    while queue:
        cur = queue.popleft()
        if cur in impacted_wps:
            continue
        impacted_wps.add(cur)
        for nxt in graph.get(cur, []):
            if nxt not in impacted_wps:
                queue.append(nxt)

    impacted_acs: set[str] = set()
    for wid in sorted(impacted_wps):
        for ac in wp_map[wid].get("acceptance_criteria", []):
            if isinstance(ac, dict) and ac.get("criterion_id"):
                impacted_acs.add(ac["criterion_id"])

    impacted_evidence: list[str] = []
    for ev in plan.get("evidence_registry", []):
        if not isinstance(ev, dict):
            continue
        ev_id = ev.get("evidence_id")
        ev_wps = set(ev.get("work_package_ids", []))
        ev_acs = set(ev.get("criterion_ids", []))
        if (ev_wps & impacted_wps) or (ev_acs & impacted_acs):
            if ev_id:
                impacted_evidence.append(ev_id)
            if apply_stale:
                ev["freshness"] = "STALE"

    return {
        "changed_requirements": sorted(req_set),
        "seed_work_packages": sorted(seed_wps),
        "impacted_work_packages": sorted(impacted_wps),
        "impacted_acceptance_criteria": sorted(impacted_acs),
        "impacted_evidence_ids": sorted(impacted_evidence),
        "replanning_required": bool(impacted_wps),
    }


def compute_progress_and_variance(
    plan: dict[str, Any],
    baseline_snapshot: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """FIX-008: Compare actual progress, effort, duration, and scope against baseline."""
    wps = [wp for wp in plan.get("work_packages", []) if isinstance(wp, dict) and wp.get("status") != "CANCELLED"]
    total_wps = len(wps)
    done_wps = sum(1 for wp in wps if wp.get("status") == "DONE")
    in_prog_wps = sum(1 for wp in wps if wp.get("status") == "IN_PROGRESS")

    planned_duration = 0.0
    actual_duration = 0.0
    actual_effort = 0.0
    for wp in wps:
        dur = (wp.get("effort") or {}).get("duration_estimate") or {}
        if isinstance(dur.get("likely"), (int, float)):
            planned_duration += float(dur["likely"])
        if isinstance(wp.get("actual_duration"), (int, float)):
            actual_duration += float(wp["actual_duration"])
        if isinstance(wp.get("actual_effort"), (int, float)):
            actual_effort += float(wp["actual_effort"])

    in_scope_reqs = {
        r.get("requirement_id")
        for r in plan.get("requirements", [])
        if isinstance(r, dict) and r.get("scope") == "IN_SCOPE" and r.get("requirement_id")
    }

    baseline_reqs = set((baseline_snapshot or {}).get("in_scope_requirement_ids", in_scope_reqs))
    baseline_effort = float((baseline_snapshot or {}).get("planned_effort_hours", planned_duration))
    baseline_duration = float((baseline_snapshot or {}).get("planned_duration", planned_duration))

    added_scope = sorted(in_scope_reqs - baseline_reqs)
    removed_scope = sorted(baseline_reqs - in_scope_reqs)
    effort_variance = round(actual_effort - baseline_effort, 2) if actual_effort > 0 else 0.0
    schedule_variance = round(actual_duration - baseline_duration, 2) if actual_duration > 0 else 0.0

    return {
        "completion_ratio": round(done_wps / total_wps, 4) if total_wps else 0.0,
        "work_packages": {"total": total_wps, "done": done_wps, "in_progress": in_prog_wps},
        "effort": {"baseline": baseline_effort, "actual": actual_effort, "variance": effort_variance},
        "schedule": {"baseline_duration": baseline_duration, "actual_duration": actual_duration, "variance": schedule_variance},
        "scope_creep": {"added_requirements": added_scope, "removed_requirements": removed_scope, "has_scope_drift": bool(added_scope or removed_scope)},
    }


def generate_post_execution_review(
    plan: dict[str, Any],
    baseline_snapshot: dict[str, Any] | None = None,
    lessons_learned: list[str] | None = None,
) -> dict[str, Any]:
    """FIX-015: Build a structured Post-Execution Review record linked to variance metrics."""
    variance = compute_progress_and_variance(plan, baseline_snapshot)
    return {
        "schema_version": "1.0.0",
        "plan_id": plan.get("plan_id"),
        "plan_version": plan.get("plan_version"),
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "lifecycle_stage": "POST_EXECUTION_REVIEW",
        "variance_summary": variance,
        "lessons_learned": lessons_learned or [],
        "review_status": "COMPLETE" if plan.get("status") == "COMPLETED" else "PRELIMINARY",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_life = sub.add_parser("lifecycle", help="validate lifecycle transition")
    p_life.add_argument("manifest", type=Path)
    p_life.add_argument("--current", required=True, choices=LIFECYCLE_STAGES)
    p_life.add_argument("--target", required=True, choices=LIFECYCLE_STAGES)

    p_imp = sub.add_parser("impact", help="analyze change impact")
    p_imp.add_argument("manifest", type=Path)
    p_imp.add_argument("--req", action="append", default=[])
    p_imp.add_argument("--wp", action="append", default=[])

    p_var = sub.add_parser("variance", help="compute progress and variance")
    p_var.add_argument("manifest", type=Path)

    args = parser.parse_args()
    plan = json.loads(args.manifest.read_text(encoding="utf-8"))
    if args.cmd == "lifecycle":
        errs = validate_lifecycle_transition(args.current, args.target, plan)
        for e in errs:
            print(f"ERROR: {e}")
        return 1 if errs else 0
    if args.cmd == "impact":
        print(json.dumps(analyze_change_impact(plan, args.req, args.wp), indent=2))
        return 0
    if args.cmd == "variance":
        print(json.dumps(compute_progress_and_variance(plan), indent=2))
        return 0
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
