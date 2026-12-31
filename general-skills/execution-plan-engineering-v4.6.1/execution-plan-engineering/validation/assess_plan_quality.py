#!/usr/bin/env python3
"""Produce an auditable planning-quality assessment, critical path and resource-risk report."""
from __future__ import annotations
import argparse, json, sys
from collections import defaultdict
from pathlib import Path

def read(p): return json.loads(Path(p).read_text(encoding='utf-8'))
def score_pct(num,den): return round(100*num/den,2) if den else 100.0

def _patterns_overlap(p1: str, p2: str) -> bool:
    """Conservative segment-prefix check for whether two glob patterns may touch the same files."""
    def prefix(pat: str) -> tuple[str, ...]:
        parts = []
        for seg in pat.replace('\\', '/').strip('/').split('/'):
            if any(ch in seg for ch in ('*', '?', '[')):
                break
            if seg:
                parts.append(seg)
        return tuple(parts)
    a, b = prefix(p1), prefix(p2)
    n = min(len(a), len(b))
    return a[:n] == b[:n]

def _has_dep_path(start: str, target: str, deps: dict[str, set[str]]) -> bool:
    seen, stack = set(), [start]
    while stack:
        cur = stack.pop()
        if cur == target:
            return True
        if cur in seen:
            continue
        seen.add(cur)
        stack.extend(deps.get(cur, set()))
    return False

def assess(manifest_path, capacities=None):
    root=manifest_path.resolve().parent; plan=read(manifest_path)
    wps={x['work_package_id']:read(root/x['contract_ref']['path']) for x in plan.get('work_packages',[])}
    ecs=defaultdict(list); vcs=defaultdict(list)
    for e in plan.get('execution_contracts',[]): ecs[e['work_package_id']].append(e)
    for e in plan.get('verification_contracts',[]): vcs[e['work_package_id']].append(e)
    reqs={r['requirement_id']:r for r in plan.get('requirements',[])}
    req_covered=set(); criteria=[]; criterion_covered=set(); testable=0
    for wid,wp in wps.items():
        for rr in wp.get('requirement_refs',[]): req_covered.add(rr['id'])
        criterion_ids={c['criterion_id'] for c in wp.get('acceptance_criteria',[])}
        covered=set()
        for vc_entry in vcs[wid]:
            vc=read(root/vc_entry['contract_ref']['path']); covered|={x['criterion_id'] for x in vc.get('criterion_coverage',[])}
        criterion_covered|=covered
        for c in wp.get('acceptance_criteria',[]):
            t=c.get('testability',{}); ok=bool(t.get('observable_condition') and t.get('pass_condition') and t.get('verification_method'))
            if ok and t.get('classification')=='QUANTITATIVE': ok=bool(t.get('measurement',{}).get('metric') and t.get('measurement',{}).get('unit'))
            if ok and 'MIGRATION_REQUIRES' in (t.get('observable_condition','')+t.get('pass_condition','')): ok=False
            testable += int(ok); criteria.append({'work_package_id':wid,'criterion_id':c['criterion_id'],'testable':ok,'covered_by_verification_contract':c['criterion_id'] in covered})
    in_scope={rid for rid,r in reqs.items() if str(r.get('status','')).upper()=='IN_SCOPE'}
    all_criteria={c['criterion_id'] for wp in wps.values() for c in wp.get('acceptance_criteria',[])}
    deps={wid:{x['id'] for x in wp.get('dependency_refs',[])} for wid,wp in wps.items()}
    # Critical-path estimate: convert durations to hours and compute longest path on validated DAG when all data exists.
    dur={}; duration_gaps=[]; duration_not_applicable=[]; resource_gaps=[]
    for wid,wp in wps.items():
        est=wp.get('duration_estimate',{})
        if est.get('status')=='ESTIMATED' and all(isinstance(est.get(k),(int,float)) for k in ('minimum','likely','maximum')):
            factor={'HOURS':1,'DAYS':8,'WEEKS':40}.get(est.get('unit'),None)
            if factor and 0<=est['minimum']<=est['likely']<=est['maximum']: dur[wid]=est['likely']*factor
            else: duration_gaps.append(wid)
        elif est.get('status')=='NOT_APPLICABLE' and est.get('rationale'):
            duration_not_applicable.append(wid); duration_gaps.append(wid)
        else: duration_gaps.append(wid)
        if wp.get('resource_assessment',{}).get('status') not in ('ESTIMATED','NOT_REQUIRED'):
            resource_gaps.append(wid)
    visiting=set(); memo={}; cycles=[]
    def longest(n):
        if n in visiting: cycles.append(n); return 0
        if n in memo:return memo[n]
        visiting.add(n); best=max((longest(d) for d in deps.get(n,set()) if d in wps),default=0); visiting.remove(n)
        memo[n]=best+dur.get(n,0); return memo[n]
    for wid in wps: longest(wid)
    critical_hours=max(memo.values(),default=None) if not duration_gaps and not cycles else None
    # Shared-resource collision warning within same schedule wave.
    waves={x['wave_id']:x for x in plan.get('schedule_waves',[])}; conflicts=[]
    wave_members=defaultdict(list)
    for w in plan.get('schedule_waves',[]):
        for wid in w.get('work_package_ids',[]): wave_members[w['wave_id']].append(wid)
    for wave_id,members in wave_members.items():
        usage=defaultdict(float)
        for wid in members:
            for r in wps.get(wid,{}).get('resource_estimates',[]):
                group=r.get('shared_resource_group') or r.get('role'); usage[group]+=r.get('quantity',0)
        for group,total in usage.items():
            cap=(capacities or {}).get(group)
            if cap is not None and total>cap: conflicts.append({'wave_id':wave_id,'resource_group':group,'demand':total,'capacity':cap})
            elif cap is None and total>1: conflicts.append({'wave_id':wave_id,'resource_group':group,'demand':total,'capacity':'UNASSESSED'})
    # Write-scope overlap check for parallel waves and parallelism opportunity discovery for sequential WPs.
    ec_docs={wid:[read(root/e['contract_ref']['path']) for e in ecs[wid]] for wid in wps}
    def wp_allows(wid):
        pats=[]
        for ec in ec_docs.get(wid,[]):
            ws=ec.get('write_scope',{})
            if ws.get('mode')=='ALLOW_LIST': pats.extend(ws.get('allow',[]))
            else: pats.append('**')
        return pats
    def wp_groups(wid):
        return {r.get('shared_resource_group') or r.get('role') for r in wps.get(wid,{}).get('resource_estimates',[])}
    write_scope_overlaps=[]
    for wave_id,members in wave_members.items():
        if waves.get(wave_id,{}).get('parallelism_class') in ('PARALLEL_CANDIDATE','PARALLEL_CONDITIONAL') and len(members)>1:
            for i in range(len(members)):
                for j in range(i+1,len(members)):
                    w1,w2=members[i],members[j]
                    p1s,p2s=wp_allows(w1),wp_allows(w2)
                    overlapping=[(a,b) for a in p1s for b in p2s if _patterns_overlap(a,b)]
                    if overlapping:
                        write_scope_overlaps.append({'wave_id':wave_id,'work_packages':[w1,w2],'overlapping_patterns':overlapping[:5]})
    parallelism_opportunities=[]
    seq_wps=[wid for w in plan.get('schedule_waves',[]) if w.get('parallelism_class')=='SEQUENTIAL' for wid in w.get('work_package_ids',[]) if wid in wps]
    for i in range(len(seq_wps)):
        for j in range(i+1,len(seq_wps)):
            w1,w2=seq_wps[i],seq_wps[j]
            if _has_dep_path(w1,w2,deps) or _has_dep_path(w2,w1,deps):
                continue
            p1s,p2s=wp_allows(w1),wp_allows(w2)
            if not p1s or not p2s:
                continue
            if any(_patterns_overlap(a,b) for a in p1s for b in p2s):
                continue
            shared_res=wp_groups(w1)&wp_groups(w2)
            parallelism_opportunities.append({'work_packages':[w1,w2],'disjoint_write_scope':True,'shared_resource_groups':sorted(shared_res),'suggested_class':'PARALLEL_CONDITIONAL' if shared_res else 'PARALLEL_CANDIDATE'})
    metrics={
      'requirement_coverage_pct':score_pct(len(req_covered & in_scope),len(in_scope)),
      'acceptance_contract_coverage_pct':score_pct(len(all_criteria & criterion_covered),len(all_criteria)),
      'acceptance_testability_pct':score_pct(testable,len(criteria)),
      'execution_contract_presence_pct':score_pct(sum(bool(ecs[w]) for w in wps),len(wps)),
      'verification_contract_presence_pct':score_pct(sum(bool(vcs[w]) for w in wps),len(wps)),
      'duration_estimation_pct':score_pct(sum(wp.get('duration_estimate',{}).get('status') in ('ESTIMATED','NOT_APPLICABLE') for wp in wps.values()),len(wps)),
      'resource_assessment_pct':score_pct(len(wps)-len(resource_gaps),len(wps)),
      'schedule_assignment_pct':score_pct(len({wid for w in plan.get('schedule_waves',[]) for wid in w.get('work_package_ids',[]) } & set(wps)),len(wps)),
      'risk_assessment_pct':score_pct(sum(r.get('assessment_status')=='ASSESSED' and bool(r.get('residual_assessment')) for r in plan.get('risks',[])),len(plan.get('risks',[]))),
    }
    weights={'requirement_coverage_pct':18,'acceptance_contract_coverage_pct':14,'acceptance_testability_pct':14,'execution_contract_presence_pct':9,'verification_contract_presence_pct':9,'duration_estimation_pct':9,'resource_assessment_pct':9,'schedule_assignment_pct':9,'risk_assessment_pct':9}
    overall=round(sum(metrics[k]*w for k,w in weights.items())/sum(weights.values()),2)
    blocking_questions=[q['question_id'] for q in plan.get('open_questions',[]) if q.get('blocking') and q.get('status') in ('OPEN','BLOCKED')]
    unconfirmed=[a['assumption_id'] for a in plan.get('assumptions',[]) if a.get('status') in ('OPEN','INVALIDATED')]
    missing_contracts=[w for w in wps if not ecs[w] or not vcs[w]]
    decision='INSUFFICIENT_DATA' if duration_gaps or resource_gaps or cycles else ('NEEDS_REWORK' if overall<85 or blocking_questions or unconfirmed or missing_contracts or conflicts else 'QUALITY_REVIEW_REQUIRED')
    missing_plan_docs=[]
    for doc_name in ('README.md','decisions.md','change-log.md'):
        dp=root/doc_name
        if not dp.is_file() or not dp.read_text(encoding='utf-8',errors='ignore').strip():
            missing_plan_docs.append(doc_name)
    phases_dir=root/'phases'
    for phase in plan.get('phases',[]):
        pid=phase.get('phase_id','')
        if pid:
            matches=(list(phases_dir.glob(f'{pid}-*.md'))+list(phases_dir.glob(f'{pid}.md'))) if phases_dir.is_dir() else []
            if not any(m.is_file() and m.read_text(encoding='utf-8',errors='ignore').strip() for m in matches):
                missing_plan_docs.append(f'phases/{pid}-*.md')
    return {'plan_id':plan.get('plan_id'),'plan_version':plan.get('plan_version'),'assessment_version':'1.0.0','metrics':metrics,'weighted_score':overall,'decision':decision,
      'critical_path_estimated_hours':round(critical_hours,2) if critical_hours is not None else None,'duration_estimate_gaps':duration_gaps,'duration_not_applicable':duration_not_applicable,'resource_assessment_gaps':resource_gaps,'dependency_cycles':sorted(set(cycles)),
      'resource_conflicts':conflicts,'write_scope_overlaps':write_scope_overlaps,'parallelism_opportunities':parallelism_opportunities,'missing_plan_docs':missing_plan_docs,'missing_contract_pairs':missing_contracts,'blocking_open_questions':blocking_questions,'unresolved_assumptions':unconfirmed,
      'criterion_details':criteria,'interpretation':'This is a diagnostic metric, not an approval decision. Human/independent quality review remains mandatory.'}
def main():
    ap=argparse.ArgumentParser(description=__doc__); ap.add_argument('manifest',type=Path); ap.add_argument('--resource-capacity',type=Path); ap.add_argument('--output',type=Path)
    a=ap.parse_args(); caps=read(a.resource_capacity) if a.resource_capacity else None; out=assess(a.manifest,caps); raw=json.dumps(out,ensure_ascii=False,indent=2)
    if a.output:a.output.write_text(raw+'\n',encoding='utf-8')
    print(raw); return 1 if out['decision']=='NEEDS_REWORK' else 0
if __name__=='__main__': raise SystemExit(main())
