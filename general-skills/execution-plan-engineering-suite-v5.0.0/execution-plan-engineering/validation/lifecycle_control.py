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
    completion_decisions: list[dict[str, Any]] | None = None,
    require_standalone: bool = False,
) -> list[str]:
    """Enforce lifecycle transitions. In strict mode, decisions must already have passed validate_completion_decision against exact files/evidence."""
    errors: list[str] = []
    if current_stage not in STAGE_INDEX:
        return [f"unknown current lifecycle stage: {current_stage!r}"]
    if target_stage not in STAGE_INDEX:
        return [f"unknown target lifecycle stage: {target_stage!r}"]
    cur_idx, tgt_idx = STAGE_INDEX[current_stage], STAGE_INDEX[target_stage]
    if cur_idx == tgt_idx:
        return []
    if tgt_idx < cur_idx:
        control = plan.get("lifecycle_control") or {}
        if not (control.get("rework_authorized") is True and str(control.get("change_id") or "").strip() and str(control.get("rework_reason") or "").strip()):
            return [f"backward transition from {current_stage} to {target_stage} requires lifecycle_control.rework_authorized, change_id, and rework_reason"]
        if cur_idx - tgt_idx > 1:
            return [f"backward transition cannot skip lifecycle stages from {current_stage} to {target_stage}"]
    elif tgt_idx > cur_idx + 1:
        return [f"cannot skip lifecycle stages from {current_stage} directly to {target_stage}"]

    if tgt_idx > STAGE_INDEX["PLAN_INITIATION"] and not plan.get("sources"):
        errors.append("cannot leave PLAN_INITIATION without at least one registered source")
    if tgt_idx > STAGE_INDEX["PLAN_ENGINEERING"] and (not plan.get("requirements") or not plan.get("work_packages")):
        errors.append("cannot leave PLAN_ENGINEERING without requirements and work_packages")
    if tgt_idx > STAGE_INDEX["PLAN_REVIEW_AND_APPROVAL"] and plan.get("status") not in {"BASELINED", "IN_PROGRESS", "COMPLETED"}:
        errors.append("cannot enter EXECUTION_PREPARATION before plan status is BASELINED")

    if tgt_idx >= STAGE_INDEX["ACCEPTANCE_AND_CLOSURE"]:
        unfinished = [wp.get("work_package_id", "<unknown>") for wp in plan.get("work_packages", [])
                      if isinstance(wp, dict) and wp.get("status") not in {"DONE", "CANCELLED"}]
        if unfinished:
            errors.append("cannot enter ACCEPTANCE_AND_CLOSURE with unfinished work packages: " + ", ".join(unfinished))
        required_wps = {wp.get("work_package_id"): wp for wp in plan.get("work_packages", [])
                        if isinstance(wp, dict) and wp.get("status") == "DONE"}
        if require_standalone:
            decisions = completion_decisions or []
            accepted = {}
            seen_decision_ids=set()
            for decision in decisions:
                if not isinstance(decision, dict):
                    continue
                decision_id=decision.get("decision_id")
                if decision_id and decision_id in seen_decision_ids:
                    errors.append(f"duplicate Completion Decision decision_id {decision_id}")
                if decision_id: seen_decision_ids.add(decision_id)
                if decision.get("decision") != "ACCEPTED":
                    continue
                if decision.get("plan_id") != plan.get("plan_id") or decision.get("plan_version") != plan.get("plan_version"):
                    continue
                wp_id = decision.get("work_package_id")
                wp = required_wps.get(wp_id)
                if wp and decision.get("work_package_revision") == wp.get("contract_revision"):
                    if wp_id in accepted:
                        errors.append(f"WorkPackage {wp_id} has multiple ACCEPTED Completion Decisions")
                    accepted[wp_id] = decision
            missing_records = sorted(set(required_wps) - set(accepted))
            if missing_records:
                errors.append("cannot enter ACCEPTANCE_AND_CLOSURE without validated standalone ACCEPTED Completion Decisions for: " + ", ".join(missing_records))
        else:
            # Compatibility path for historical v4.8/v4.9 in-memory callers only.
            records = plan.get("verification_records", [])
            accepted = {r.get("work_package_id") for r in records if isinstance(r, dict)
                        and r.get("overall_verdict") == "PASS"
                        and (r.get("completion_decision") or {}).get("decision") == "ACCEPTED"}
            missing_records = sorted(set(required_wps) - accepted)
            if missing_records:
                errors.append("cannot enter ACCEPTANCE_AND_CLOSURE without accepted PASS Verification Records for: " + ", ".join(missing_records))
    if tgt_idx == STAGE_INDEX["POST_EXECUTION_REVIEW"]:
        if plan.get("status") != "COMPLETED":
            errors.append("cannot enter POST_EXECUTION_REVIEW before plan status is COMPLETED")
        if any(isinstance(wp, dict) and wp.get("status") not in {"DONE", "CANCELLED"} for wp in plan.get("work_packages", [])):
            errors.append("cannot enter POST_EXECUTION_REVIEW while any WorkPackage is unfinished")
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
    """Compute progress/variance; reject negative or malformed actual measurements."""
    wps = [wp for wp in plan.get("work_packages", []) if isinstance(wp, dict) and wp.get("status") != "CANCELLED"]
    total_wps = len(wps)
    done_wps = sum(1 for wp in wps if wp.get("status") == "DONE")
    in_prog_wps = sum(1 for wp in wps if wp.get("status") == "IN_PROGRESS")

    planned_duration = 0.0
    actual_duration = 0.0
    actual_effort = 0.0
    duration_observed = effort_observed = False
    for wp in wps:
        effort = wp.get("effort") or {}
        dur = effort.get("duration_estimate") or {}
        if isinstance(dur.get("likely"), (int, float)) and not isinstance(dur.get("likely"), bool):
            if dur["likely"] < 0:
                raise ValueError(f"negative planned duration for {wp.get('work_package_id')}")
            planned_duration += float(dur["likely"])
        for field, total_name in (("actual_duration", "duration"), ("actual_effort", "effort")):
            value = wp.get(field)
            if value is None:
                continue
            if isinstance(value, bool) or not isinstance(value, (int, float)) or value < 0:
                raise ValueError(f"{field} for {wp.get('work_package_id')} must be a non-negative number or null")
            if total_name == "duration":
                actual_duration += float(value); duration_observed = True
            else:
                actual_effort += float(value); effort_observed = True

    in_scope_reqs = {r.get("requirement_id") for r in plan.get("requirements", [])
                     if isinstance(r, dict) and r.get("scope") == "IN_SCOPE" and r.get("requirement_id")}
    baseline_reqs = set((baseline_snapshot or {}).get("in_scope_requirement_ids", in_scope_reqs))
    baseline_effort = float((baseline_snapshot or {}).get("planned_effort_hours", planned_duration))
    baseline_duration = float((baseline_snapshot or {}).get("planned_duration", planned_duration))
    if baseline_effort < 0 or baseline_duration < 0:
        raise ValueError("baseline effort and duration must be non-negative")

    added_scope, removed_scope = sorted(in_scope_reqs - baseline_reqs), sorted(baseline_reqs - in_scope_reqs)
    effort_variance = round(actual_effort - baseline_effort, 2) if effort_observed else None
    schedule_variance = round(actual_duration - baseline_duration, 2) if duration_observed else None
    return {
        "completion_ratio": round(done_wps / total_wps, 4) if total_wps else 0.0,
        "work_packages": {"total": total_wps, "done": done_wps, "in_progress": in_prog_wps},
        "effort": {"baseline": baseline_effort, "actual": round(actual_effort, 2) if effort_observed else None, "variance": effort_variance, "measurement_status": "OBSERVED" if effort_observed else "NOT_RECORDED"},
        "schedule": {"baseline_duration": baseline_duration, "actual_duration": round(actual_duration, 2) if duration_observed else None, "variance": schedule_variance, "measurement_status": "OBSERVED" if duration_observed else "NOT_RECORDED"},
        "scope_creep": {"added_requirements": added_scope, "removed_requirements": removed_scope, "has_scope_drift": bool(added_scope or removed_scope)},
    }


def generate_post_execution_review(
    plan: dict[str, Any],
    baseline_snapshot: dict[str, Any] | None = None,
    lessons_learned: list[str] | None = None,
    completion_decisions: list[dict[str, Any]] | None = None,
    require_standalone: bool = False,
) -> dict[str, Any]:
    """FIX-015: Build a structured Post-Execution Review record linked to variance metrics."""
    variance = compute_progress_and_variance(plan, baseline_snapshot)
    work_packages = [wp for wp in plan.get("work_packages", []) if isinstance(wp, dict)]
    if require_standalone:
        revisions={wp.get("work_package_id"):wp.get("contract_revision") for wp in work_packages if isinstance(wp,dict)}
        accepted = {d.get("work_package_id") for d in (completion_decisions or []) if isinstance(d, dict)
                    and d.get("decision") == "ACCEPTED" and d.get("plan_id") == plan.get("plan_id")
                    and d.get("plan_version") == plan.get("plan_version")
                    and revisions.get(d.get("work_package_id")) == d.get("work_package_revision")}
    else:
        accepted = {r.get("work_package_id") for r in plan.get("verification_records", []) if isinstance(r, dict)
                    and r.get("overall_verdict") == "PASS"
                    and (r.get("completion_decision") or {}).get("decision") == "ACCEPTED"}
    done_ids = {wp.get("work_package_id") for wp in work_packages if wp.get("status") == "DONE"}
    all_work_closed = bool(work_packages) and all(wp.get("status") in {"DONE", "CANCELLED"} for wp in work_packages)
    verification_complete = done_ids <= accepted
    review_status = "COMPLETE" if plan.get("status") == "COMPLETED" and all_work_closed and verification_complete else "BLOCKED" if plan.get("status") == "COMPLETED" else "PRELIMINARY"
    return {
        "schema_version": "1.0.0",
        "plan_id": plan.get("plan_id"),
        "plan_version": plan.get("plan_version"),
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "lifecycle_stage": "POST_EXECUTION_REVIEW",
        "variance_summary": variance,
        "lessons_learned": lessons_learned or [],
        "review_status": review_status,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_life = sub.add_parser("lifecycle", help="validate lifecycle transition")
    p_life.add_argument("manifest", type=Path)
    p_life.add_argument("--current", required=True, choices=LIFECYCLE_STAGES)
    p_life.add_argument("--target", required=True, choices=LIFECYCLE_STAGES)
    p_life.add_argument("--completion-decisions-dir", type=Path, help="Directory of standalone Completion Decision JSON records")
    p_life.add_argument("--verification-records-dir", type=Path, help="Root containing exact Verification Record files")
    p_life.add_argument("--evidence-artifacts-root", type=Path, help="Root used to resolve every evidence_ref referenced by an accepted Verification Record")

    p_imp = sub.add_parser("impact", help="analyze change impact")
    p_imp.add_argument("manifest", type=Path)
    p_imp.add_argument("--req", action="append", default=[])
    p_imp.add_argument("--wp", action="append", default=[])
    p_imp.add_argument("--apply-stale", action="store_true", help="mark impacted evidence STALE and atomically persist the manifest")

    p_var = sub.add_parser("variance", help="compute progress and variance")
    p_var.add_argument("manifest", type=Path)

    args = parser.parse_args()
    plan = json.loads(args.manifest.read_text(encoding="utf-8"))
    if args.cmd == "lifecycle":
        decisions: list[dict[str, Any]] = []
        strict = args.target in {"ACCEPTANCE_AND_CLOSURE", "POST_EXECUTION_REVIEW"}
        if strict:
            if not args.completion_decisions_dir or not args.verification_records_dir or not args.evidence_artifacts_root:
                print("ERROR: v5.0 closure requires --completion-decisions-dir, --verification-records-dir, and --evidence-artifacts-root")
                return 2
            sys.path.insert(0, str(ROOT / "execution-plan-engineering" / "validation"))
            from validate_completion_decision import validate as validate_cd
            for path in sorted(args.completion_decisions_dir.glob("*.json")):
                decision = json.loads(path.read_text(encoding="utf-8"))
                matching_wps = [wp for wp in plan.get("work_packages", []) if isinstance(wp, dict) and wp.get("work_package_id") == decision.get("work_package_id")]
                approved_wp = matching_wps[0] if len(matching_wps) == 1 else None
                decision_errors = validate_cd(decision, args.verification_records_dir, approved_wp, args.evidence_artifacts_root)
                if approved_wp is None:
                    decision_errors.append("Completion Decision must resolve to exactly one WorkPackage in the plan")
                for error in decision_errors:
                    print(f"ERROR: {path.name}: {error}")
                if not decision_errors:
                    decisions.append(decision)
        errs = validate_lifecycle_transition(args.current, args.target, plan, decisions, require_standalone=strict)
        for e in errs:
            print(f"ERROR: {e}")
        return 1 if errs else 0
    if args.cmd == "impact":
        impact = analyze_change_impact(plan, args.req, args.wp, apply_stale=args.apply_stale)
        if args.apply_stale:
            temp = args.manifest.with_suffix(args.manifest.suffix + ".tmp")
            temp.write_text(json.dumps(plan, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
            temp.replace(args.manifest)
        print(json.dumps({"impact": impact, "persisted": bool(args.apply_stale)}, indent=2, ensure_ascii=False))
        return 0
    if args.cmd == "variance":
        print(json.dumps(compute_progress_and_variance(plan), indent=2))
        return 0
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
