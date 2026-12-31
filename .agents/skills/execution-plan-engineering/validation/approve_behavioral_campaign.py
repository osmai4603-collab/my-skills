#!/usr/bin/env python3
"""Record independent campaign-level approval after validating all v4.6 behavioral scenarios."""
from __future__ import annotations
import argparse, json, subprocess, sys
from datetime import datetime
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
def main():
    ap=argparse.ArgumentParser(description=__doc__); ap.add_argument('results',type=Path)
    ap.add_argument('--approver-id',required=True); ap.add_argument('--approval-reference',required=True)
    ap.add_argument('--approved-at',required=True,help='Timezone-aware ISO-8601 timestamp')
    ap.add_argument('--authority-reference',required=True,help='Reference proving approval authority')
    a=ap.parse_args()
    try:
        d=json.loads(a.results.read_text(encoding='utf-8'))
        dt=datetime.fromisoformat(a.approved_at.replace('Z','+00:00'))
        if dt.tzinfo is None: raise ValueError('approved-at must include a timezone')
    except Exception as e: print(f'FAIL: invalid input: {e}',file=sys.stderr); return 2
    rows=d.get('scenario_results',[])
    if d.get('skill_version')!='4.6.0' or len(rows)!=44 or len({x.get('scenario_id') for x in rows})!=44 or any(x.get('status')!='PASS' for x in rows):
        print('FAIL: campaign-level approval requires all 44 unique scenarios PASS',file=sys.stderr); return 1
    if d.get('campaign_status')!='PASSED_SCENARIOS_PENDING_APPROVAL':
        print('FAIL: campaign must first be fully executed and reviewer-passed',file=sys.stderr); return 1
    precheck=subprocess.run([sys.executable,str(ROOT/'execution-plan-engineering'/'validation'/'validate_qualification_evidence.py'),str(a.results)],capture_output=True,text=True)
    if precheck.returncode:
        print('FAIL: full campaign evidence does not validate before approval: '+precheck.stdout+precheck.stderr,file=sys.stderr); return 1
    if a.approver_id in (d.get('agent_identity'),d.get('reviewer_identity')):
        print('FAIL: campaign approver must be independent from planner and scenario reviewer',file=sys.stderr); return 1
    if not a.approval_reference.strip() or not a.authority_reference.strip():
        print('FAIL: approval and authority references are required',file=sys.stderr); return 2
    d['campaign_status']='APPROVED'; d['campaign_approver_identity']=a.approver_id
    d['campaign_approved_at']=dt.isoformat(timespec='seconds'); d['campaign_approval_reference']=a.approval_reference
    d['campaign_authority_reference']=a.authority_reference
    a.results.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    check=subprocess.run([sys.executable,str(ROOT/'execution-plan-engineering'/'validation'/'validate_qualification_evidence.py'),str(a.results)],capture_output=True,text=True)
    if check.returncode:
        print('FAIL: post-approval evidence validation failed; approval update is retained for audit but campaign is invalid.'); print(check.stdout+check.stderr); return 1
    print('PASS: campaign-level approval recorded and all behavioral evidence validated. This does not approve the software release.')
    return 0
if __name__=='__main__': raise SystemExit(main())
