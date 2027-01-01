#!/usr/bin/env python3
"""Diagnostic quality scorer for execution-plan.json (Section 13 metrics & critical path)."""
from __future__ import annotations

import argparse
import json
import sys
from collections import defaultdict, deque
from pathlib import Path
from typing import Any


def _compute_critical_path(tasks: list[dict[str, Any]]) -> dict[str, Any]:
    task_map = {t["work_package_id"]: t for t in tasks if isinstance(t, dict) and t.get("status") != "CANCELLED" and t.get("work_package_id")}
    durations: dict[str, float] = {}
    for tid, t in task_map.items():
        dur = (t.get("effort") or {}).get("duration_estimate")
        if isinstance(dur, dict) and isinstance(dur.get("likely"), (int, float)):
            durations[tid] = float(dur["likely"])
    if len(durations) != len(task_map) or not task_map:
        return {"computable": False, "reason": "Missing duration_estimate.likely on one or more active tasks.", "critical_path_tasks": [], "total_likely_duration": None}

    graph: dict[str, list[str]] = defaultdict(list)
    indegree = {tid: 0 for tid in task_map}
    preds: dict[str, list[str]] = defaultdict(list)
    for tid, t in task_map.items():
        for dep in t.get("depends_on", []):
            pid = dep.get("work_package_id") if isinstance(dep, dict) else None
            if pid in task_map:
                graph[pid].append(tid)
                preds[tid].append(pid)
                indegree[tid] += 1

    queue = deque([tid for tid, deg in indegree.items() if deg == 0])
    topo: list[str] = []
    while queue:
        cur = queue.popleft()
        topo.append(cur)
        for nxt in graph[cur]:
            indegree[nxt] -= 1
            if indegree[nxt] == 0:
                queue.append(nxt)
    if len(topo) != len(task_map):
        return {"computable": False, "reason": "Dependency graph contains a cycle.", "critical_path_tasks": [], "total_likely_duration": None}

    earliest_finish: dict[str, float] = {}
    prev_critical: dict[str, str | None] = {}
    for tid in topo:
        best_prev = None
        best_start = 0.0
        for p in preds[tid]:
            if earliest_finish[p] > best_start:
                best_start = earliest_finish[p]
                best_prev = p
        earliest_finish[tid] = best_start + durations[tid]
        prev_critical[tid] = best_prev

    end_task = max(topo, key=lambda x: earliest_finish[x])
    path: list[str] = []
    cur: str | None = end_task
    while cur is not None:
        path.append(cur)
        cur = prev_critical[cur]
    path.reverse()
    return {
        "computable": True,
        "reason": None,
        "critical_path_tasks": path,
        "total_likely_duration": round(earliest_finish[end_task], 2),
    }


def assess_plan_quality(plan: dict[str, Any]) -> dict[str, Any]:
    reqs = [r for r in plan.get("requirements", []) if isinstance(r, dict)]
    in_scope = [r for r in reqs if r.get("scope") == "IN_SCOPE"]
    tasks = [t for t in plan.get("work_packages", []) if isinstance(t, dict) and t.get("status") != "CANCELLED"]
    waves = [w for w in plan.get("schedule_waves", []) if isinstance(w, dict)]
    risks = [r for r in plan.get("risks", []) if isinstance(r, dict)]
    open_qs = [q for q in plan.get("open_questions", []) if isinstance(q, dict)]
    sources = [s for s in plan.get("sources", []) if isinstance(s, dict)]

    req_with_tasks = sum(1 for r in in_scope if r.get("work_package_ids"))
    req_with_acs = sum(1 for r in in_scope if r.get("acceptance_criterion_ids"))
    justified_tasks = sum(1 for t in tasks if t.get("requirement_ids"))

    scheduled_ids = {tid for w in waves for tid in w.get("work_package_ids", [])}
    scheduled_tasks = sum(1 for t in tasks if t.get("work_package_id") in scheduled_ids)

    parallel_waves = [w for w in waves if w.get("execution_mode") == "PARALLEL"]
    reviewed_parallel = sum(
        1 for w in parallel_waves
        if isinstance(w.get("parallel_assessment"), dict)
        and w["parallel_assessment"].get("status") == "REVIEWED"
        and w.get("integration_owner")
    )

    all_acs = [ac for t in tasks for ac in t.get("acceptance_criteria", []) if isinstance(ac, dict)]
    structured_testability_acs = sum(1 for ac in all_acs if isinstance(ac.get("testability"), dict))

    assessed_risks = sum(1 for r in risks if r.get("assessment_status") == "ASSESSED")
    mitigated_risks = sum(1 for r in risks if r.get("mitigations") or r.get("mitigation_actions"))
    unresolved_count = sum(1 for r in reqs if r.get("scope") == "UNRESOLVED") + sum(1 for q in open_qs if q.get("status") == "OPEN")
    partial_sources = sum(1 for s in sources if s.get("review_status") != "REVIEWED")

    # FIX-005: Source section coverage & non-functional coverage
    sources_with_sections = [s for s in sources if isinstance(s.get("section_coverage"), list)]
    mapped_sections = sum(len(s.get("section_coverage", [])) for s in sources_with_sections)
    nfr_count = sum(
        1 for r in in_scope
        if r.get("type") in {"NON_FUNCTIONAL", "SECURITY", "PERFORMANCE", "RELIABILITY", "COMPLIANCE"}
    )

    # FIX-007: Resource capacity checks per wave
    cap = plan.get("resource_capacity") or {}
    task_map = {t.get("work_package_id"): t for t in tasks if t.get("work_package_id")}
    over_allocated: list[str] = []
    if isinstance(cap, dict) and cap:
        for w in waves:
            counts: dict[str, int] = defaultdict(int)
            for tid in w.get("work_package_ids", []):
                t = task_map.get(tid, {})
                owner = t.get("owner") or t.get("responsible_role")
                if isinstance(owner, str) and owner in cap:
                    counts[owner] += 1
            for owner, cnt in counts.items():
                mx = (cap[owner] or {}).get("max_concurrent_tasks")
                if isinstance(mx, int) and cnt > mx:
                    over_allocated.append(f"{w.get('wave_id')}:{owner}({cnt}>{mx})")

    # FIX-013: AC specificity & composite quality score
    vague_terms = ("works properly", "as expected", "good quality", "fast enough", "tbd")
    specific_acs = sum(
        1 for ac in all_acs
        if isinstance(ac.get("statement"), str)
        and len(ac["statement"].strip()) >= 12
        and not any(v in ac["statement"].lower() for v in vague_terms)
    )

    def ratio(num: int, den: int) -> float | None:
        return round(num / den, 4) if den > 0 else None

    metrics = {
        "requirement_coverage": {"covered": req_with_tasks, "total": len(in_scope), "ratio": ratio(req_with_tasks, len(in_scope))},
        "acceptance_coverage": {"covered": req_with_acs, "total": len(in_scope), "ratio": ratio(req_with_acs, len(in_scope))},
        "structured_testability_coverage": {"covered": structured_testability_acs, "total": len(all_acs), "ratio": ratio(structured_testability_acs, len(all_acs))},
        "task_justification": {"justified": justified_tasks, "total": len(tasks), "ratio": ratio(justified_tasks, len(tasks))},
        "schedule_coverage": {"scheduled": scheduled_tasks, "total": len(tasks), "ratio": ratio(scheduled_tasks, len(tasks))},
        "parallel_wave_completeness": {"complete": reviewed_parallel, "total": len(parallel_waves), "ratio": ratio(reviewed_parallel, len(parallel_waves))},
        "risk_completeness": {"assessed": assessed_risks, "mitigated": mitigated_risks, "total": len(risks), "ratio": ratio(assessed_risks, len(risks))},
        "decision_transparency": {"unresolved_items": unresolved_count, "unreviewed_sources": partial_sources},
        "source_section_coverage": {"sources_with_manifest": len(sources_with_sections), "total_sources": len(sources), "mapped_sections": mapped_sections},
        "non_functional_requirements": nfr_count,
        "capacity_checks": {"over_allocated": over_allocated, "has_over_allocation": bool(over_allocated)},
        "ac_specificity": {"specific": specific_acs, "total": len(all_acs), "ratio": ratio(specific_acs, len(all_acs))},
        "critical_path": _compute_critical_path(tasks),
    }

    score_parts = [
        ratio(req_with_tasks, len(in_scope)) or 0.0,
        ratio(req_with_acs, len(in_scope)) or 0.0,
        ratio(justified_tasks, len(tasks)) or 0.0,
        ratio(scheduled_tasks, len(tasks)) or 0.0,
        ratio(specific_acs, len(all_acs)) or 0.0,
    ]
    overall_score = round((sum(score_parts) / len(score_parts)) * 100, 1)
    if over_allocated:
        overall_score = max(0.0, round(overall_score - 10.0, 1))
    metrics["overall_quality_score"] = overall_score

    blockers: list[str] = []
    if len(in_scope) > 0 and req_with_tasks < len(in_scope):
        blockers.append("Not all IN_SCOPE requirements are linked to tasks.")
    if len(in_scope) > 0 and req_with_acs < len(in_scope):
        blockers.append("Not all IN_SCOPE requirements have acceptance criteria.")
    if unresolved_count > 0:
        blockers.append(f"{unresolved_count} unresolved requirement(s) or open question(s) remain.")
    if partial_sources > 0:
        blockers.append(f"{partial_sources} source(s) are not fully REVIEWED.")
    if over_allocated:
        blockers.append(f"Resource capacity over-allocated: {', '.join(over_allocated)}.")

    return {
        "plan_id": plan.get("plan_id"),
        "plan_version": plan.get("plan_version"),
        "status": plan.get("status"),
        "metrics": metrics,
        "quality_blockers": blockers,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path, help="path to execution-plan.json")
    parser.add_argument("--json", action="store_true", help="output JSON report")
    args = parser.parse_args()
    try:
        plan = json.loads(args.manifest.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: cannot load manifest: {exc}", file=sys.stderr)
        return 2
    report = assess_plan_quality(plan)
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        m = report["metrics"]
        print(f"Plan Quality Report: {report['plan_id']} v{report['plan_version']} ({report['status']})")
        print(f"- Requirement coverage: {m['requirement_coverage']['covered']}/{m['requirement_coverage']['total']}")
        print(f"- Acceptance coverage: {m['acceptance_coverage']['covered']}/{m['acceptance_coverage']['total']}")
        print(f"- Structured testability: {m['structured_testability_coverage']['covered']}/{m['structured_testability_coverage']['total']}")
        print(f"- Task justification: {m['task_justification']['justified']}/{m['task_justification']['total']}")
        print(f"- Schedule coverage: {m['schedule_coverage']['scheduled']}/{m['schedule_coverage']['total']}")
        print(f"- Unresolved items: {m['decision_transparency']['unresolved_items']}, unreviewed sources: {m['decision_transparency']['unreviewed_sources']}")
        cp = m["critical_path"]
        print(f"- Critical path: {' -> '.join(cp['critical_path_tasks']) if cp['computable'] else cp['reason']}")
        if report["quality_blockers"]:
            print("Quality blockers:")
            for b in report["quality_blockers"]:
                print(f"  * {b}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
