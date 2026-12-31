#!/usr/bin/env python3
"""Analyze downstream impact of a proposed plan change without mutating source files."""
from __future__ import annotations
import argparse, json, sys
from collections import defaultdict, deque
from pathlib import Path

def load(p): return json.loads(Path(p).read_text(encoding='utf-8'))
def analyze(plan, change):
    change_id=change.get('change_id','CR-UNASSIGNED'); kind=change.get('change_type','OTHER'); targets=set(change.get('target_ids',[]))
    wps={x['work_package_id']:x for x in plan.get('work_packages',[])}
    ecs=plan.get('execution_contracts',[]); vcs=plan.get('verification_contracts',[])
    req_to_wp=defaultdict(set); criterion_to_wp=defaultdict(set)
    for wid,wp in wps.items():
        contract=wp.get('contract_ref',{})
        wpdoc={}
        try: wpdoc=load(Path(plan['_bundle_root'])/contract['path'])
        except Exception: pass
        for rr in wpdoc.get('requirement_refs',[]): req_to_wp[rr.get('id')].add(wid)
        for criterion in wpdoc.get('acceptance_criteria',[]):
            criterion_to_wp[criterion.get('criterion_id')].add(wid)
            for rid in criterion.get('requirement_refs',[]): req_to_wp[rid].add(wid)
    direct=set(); requirements=set(); criteria=set(); changed_ec=set(); changed_vc=set()
    if kind=='REQUIREMENT':
        requirements=targets
        for rid in targets: direct |= req_to_wp.get(rid,set())
    elif kind=='WORK_PACKAGE': direct |= targets
    elif kind in ('EXECUTION_METHOD','VERIFICATION_METHOD'):
        for target in targets:
            prefix='EC' if kind=='EXECUTION_METHOD' else 'VC'
            for entry in (ecs if prefix=='EC' else vcs):
                if entry.get('execution_contract_id' if prefix=='EC' else 'verification_contract_id')==target:
                    direct.add(entry.get('work_package_id'))
                    (changed_ec if prefix=='EC' else changed_vc).add(target)
    elif kind=='EVIDENCE':
        evidence={x.get('evidence_id'):x for x in plan.get('evidence_registry',[])}
        for evid in targets:
            ev=evidence.get(evid,{})
            direct |= set(ev.get('work_package_ids',[])); requirements |= set(ev.get('requirement_ids',[])); criteria |= set(ev.get('acceptance_criterion_ids',[]))
            for rid in ev.get('requirement_ids',[]): direct |= req_to_wp.get(rid,set())
            for cid in ev.get('acceptance_criterion_ids',[]): direct |= criterion_to_wp.get(cid,set())
    elif kind=='RISK':
        for wid,wp in wps.items():
            try: doc=load(Path(plan['_bundle_root'])/wp['contract_ref']['path'])
            except Exception: doc={}
            if targets & set(doc.get('risk_refs',[])): direct.add(wid)
    elif kind=='SCHEDULE': direct |= targets
    elif kind=='ARCHITECTURE': direct |= targets if targets & set(wps) else set(wps)
    else: direct |= targets & set(wps)
    # Downstream closure: dependent packages must be re-reviewed if a prerequisite changes.
    reverse=defaultdict(set)
    for wid,wp in wps.items():
        try: doc=load(Path(plan['_bundle_root'])/wp['contract_ref']['path'])
        except Exception: doc={}
        for dep in doc.get('dependency_refs',[]): reverse[dep.get('id')].add(wid)
    affected=set(direct); queue=deque(direct)
    while queue:
        current=queue.popleft()
        for dependent in reverse.get(current,set()):
            if dependent not in affected: affected.add(dependent); queue.append(dependent)
    # Affected requirement and acceptance coverage is reported for the whole dependency closure.
    for wid in affected:
        doc_entry=wps.get(wid,{})
        try: doc=load(Path(plan['_bundle_root'])/doc_entry['contract_ref']['path'])
        except Exception: doc={}
        requirements |= {x.get('id') for x in doc.get('requirement_refs',[]) if x.get('id')}
        criteria |= {x.get('criterion_id') for x in doc.get('acceptance_criteria',[]) if x.get('criterion_id')}
    affected_ec=[e.get('execution_contract_id') for e in ecs if e.get('work_package_id') in affected]
    affected_vc=[v.get('verification_contract_id') for v in vcs if v.get('work_package_id') in affected]
    evidence=[]
    for ev in plan.get('evidence_registry',[]):
        if set(ev.get('work_package_ids',[])) & affected or set(ev.get('requirement_ids',[])) & requirements or set(ev.get('acceptance_criterion_ids',[])) & criteria:
            evidence.append(ev.get('evidence_id'))
    gates={
      'REQUIREMENT':['PG1','PG3','PG6','PG8'],'WORK_PACKAGE':['PG3','PG4','PG5','PG6','PG8'],
      'EXECUTION_METHOD':['PG3','PG5','PG7','PG8'],'VERIFICATION_METHOD':['PG6','PG8'],
      'EVIDENCE':['PG0','PG2','PG6','PG7','PG8'],'SCHEDULE':['PG4','PG5','PG7','PG8'],
      'RISK':['PG7','PG8'],'ARCHITECTURE':['PG2','PG3','PG4','PG7','PG8']}.get(kind,['PG8'])
    return {'change_id':change_id,'change_type':kind,'target_ids':sorted(targets),'directly_affected_work_packages':sorted(direct),
      'transitively_affected_work_packages':sorted(affected),'affected_execution_contracts':sorted(set(affected_ec)|changed_ec),
      'affected_verification_contracts':sorted(set(affected_vc)|changed_vc),'affected_requirements':sorted(requirements),
      'evidence_to_revalidate_or_supersede':sorted(set(evidence)),'planning_gates_to_reopen':gates,
      'mandatory_actions':['Create a new contract revision; never overwrite an approved revision.','Re-run the relevant Verification Contracts and invalidate stale evidence.','Recompute schedule waves, resource conflicts and risk residuals where affected.','Obtain renewed approvals before restoring BASELINED status.'],
      'mutation_performed':False}
def main():
    ap=argparse.ArgumentParser(description=__doc__); ap.add_argument('manifest',type=Path); ap.add_argument('change',type=Path); ap.add_argument('--output',type=Path)
    a=ap.parse_args(); plan=load(a.manifest); plan['_bundle_root']=str(a.manifest.resolve().parent); change=load(a.change)
    if not change.get('target_ids'): print('ERROR: change.target_ids must be non-empty',file=sys.stderr); return 2
    out=analyze(plan,change); raw=json.dumps(out,ensure_ascii=False,indent=2)
    if a.output: a.output.write_text(raw+'\n',encoding='utf-8')
    print(raw); return 0
if __name__=='__main__': raise SystemExit(main())
