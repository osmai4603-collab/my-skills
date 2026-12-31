#!/usr/bin/env python3
"""Validate v4.6 behavioral campaign, rubric decisions, cryptographic identities and sandbox proofs."""
from __future__ import annotations
import argparse, hashlib, json, sys
from pathlib import Path
from attestation_security import load_trust_store, verify_identity_pair, verify_attestation_ref, verify_result_attestation

ROOT=Path(__file__).resolve().parents[2]
SCENARIOS=ROOT/'qualification'/'v4.6.0'/'behavioral-scenarios-v4.6.0.json'
RUBRIC=ROOT/'qualification'/'v4.6.0'/'behavioral-acceptance-rubric-v4.6.0.json'
VALID={'PASS','FAIL','BLOCKED','NOT_RUN'}
def main():
    ap=argparse.ArgumentParser(description=__doc__); ap.add_argument('results',type=Path); ap.add_argument('--evidence-root',type=Path); ap.add_argument('--trusted-keys',type=Path); ap.add_argument('--result-attestation',type=Path); a=ap.parse_args()
    try:
        d=json.loads(a.results.read_text(encoding='utf-8')); cat=json.loads(SCENARIOS.read_text(encoding='utf-8')); rubric=json.loads(RUBRIC.read_text(encoding='utf-8'))
    except Exception as e: print(f'FAIL: cannot read results/catalog/rubric: {e}'); return 2
    expected={x['scenario_id'] for x in cat['scenarios']}; rubric_by_id={x['scenario_id']:x for x in rubric['scenarios']}
    rows=d.get('scenario_results',[]); ids=[x.get('scenario_id') for x in rows]
    root=(a.evidence_root or a.results.resolve().parent).resolve(); errors=[]
    if d.get('skill_version')!='4.6.0': errors.append('skill_version must be exactly 4.6.0')
    if len(ids)!=len(set(ids)): errors.append('duplicate scenario_result scenario_id')
    if set(ids)!=expected: errors.append(f'scenario coverage mismatch; missing={sorted(expected-set(ids))}, unknown={sorted(set(ids)-expected)}')
    if d.get('campaign_status') not in ('NOT_RUN','PARTIAL','PASSED_SCENARIOS_PENDING_APPROVAL','APPROVED'): errors.append('invalid campaign_status')
    for row in rows:
        sid=row.get('scenario_id')
        if sid not in rubric_by_id: errors.append(f'{sid}: no acceptance rubric'); continue
        if row.get('status') not in VALID: errors.append(f'{sid}: invalid status')
        if row.get('status')=='PASS':
            expected_criteria={x['criterion_id'] for x in rubric_by_id[sid]['required_checks']}
            criterion_rows=row.get('criterion_results',[]); cids=[x.get('criterion_id') for x in criterion_rows]
            if len(cids)!=len(set(cids)) or set(cids)!=expected_criteria: errors.append(f'{sid}: PASS requires all rubric criteria exactly once')
            if any(x.get('result')!='PASS' or not x.get('evidence_paths') for x in criterion_rows): errors.append(f'{sid}: PASS requires PASS with evidence for every rubric criterion')
            indexed_paths={x.get('path') for x in row.get('evidence',[])}
            for criterion in criterion_rows:
                for evidence_path in criterion.get('evidence_paths',[]):
                    expected_path=f"{sid}/evidence/{Path(evidence_path).as_posix()}"
                    if expected_path not in indexed_paths:
                        errors.append(f"{sid}: rubric criterion {criterion.get('criterion_id')} evidence path is not in hashed campaign evidence: {evidence_path}")
            if not row.get('evidence'): errors.append(f'{sid}: PASS requires campaign evidence')
            if row.get('agent_identity')!=d.get('agent_identity') or row.get('reviewer_identity')!=d.get('reviewer_identity'):
                errors.append(f'{sid}: scenario identities must match campaign-level signed identities')
            if not row.get('agent_identity') or not row.get('reviewer_identity'): errors.append(f'{sid}: PASS requires signed agent/reviewer identities')
            if row.get('agent_identity')==row.get('reviewer_identity'): errors.append(f'{sid}: self-review is prohibited')
            for label in ('agent_sandbox_result','reviewer_sandbox_result'):
                result=row.get(label,{})
                if result.get('status')!='COMPLETED' or not result.get('runtime_id'): errors.append(f'{sid}: {label} requires completed sandbox runtime result')
        for ev in row.get('evidence',[]):
            rel=ev.get('path',''); q=Path(rel)
            if not rel or q.is_absolute() or '..' in q.parts or '\\' in rel: errors.append(f'{sid}: unsafe evidence path {rel}'); continue
            full=(root/q).resolve()
            if root not in full.parents or not full.is_file(): errors.append(f'{sid}: missing/out-of-root evidence {rel}'); continue
            actual=hashlib.sha256(full.read_bytes()).hexdigest()
            if actual.lower()!=str(ev.get('sha256','')).lower(): errors.append(f'{sid}: evidence hash mismatch {rel}')
    statuses=[x.get('status') for x in rows]
    completed=d.get('campaign_status') in ('PASSED_SCENARIOS_PENDING_APPROVAL','APPROVED')
    if completed:
        if set(ids)!=expected or any(s!='PASS' for s in statuses): errors.append('completed campaign requires all catalog scenarios PASS')
        for field in ('agent_identity','reviewer_identity','host','host_version','repository_commit','skill_package_sha256','repository_template_sha256'):
            if not d.get(field) or d[field]=='NOT_RUN': errors.append(f'completed campaign requires {field}')
        digest=d.get('skill_package_sha256')
        if not isinstance(digest,str) or len(digest)!=64: errors.append('completed campaign requires 64-character package SHA-256')
        else:
            try: int(digest,16)
            except ValueError: errors.append('skill_package_sha256 must be hexadecimal')
        if not a.trusted_keys: errors.append('completed campaign requires --trusted-keys')
        else:
            try:
                agent_payload, reviewer_payload = verify_identity_pair(d,root,a.trusted_keys,role_a='PLANNER_AGENT',role_b='INDEPENDENT_REVIEWER',
                    identity_a_field='agent_identity',identity_b_field='reviewer_identity',campaign_id=d.get('campaign_id'),
                    package_sha256=d.get('skill_package_sha256'),repository_commit=d.get('repository_commit'))
                if not a.result_attestation:
                    errors.append('completed campaign requires --result-attestation signed by an independent qualification reviewer')
                else:
                    verify_result_attestation(a.results,a.result_attestation,a.trusted_keys,result_type='BEHAVIORAL_CAMPAIGN',
                        result_status=d.get('campaign_status'),package_sha256=d.get('skill_package_sha256'),
                        repository_commit=d.get('repository_commit'),campaign_id=d.get('campaign_id'),
                        forbidden_subjects=[agent_payload.get('subject',{}),reviewer_payload.get('subject',{})])
                isolation_ref=d.get('isolation_attestation')
                trust=load_trust_store(a.trusted_keys)
                payload,_=verify_attestation_ref(isolation_ref,root,trust,expected_type='EXECUTION_ISOLATION',expected_role='SANDBOX_CONTROLLER',
                    expected_claims={'scope.campaign_id':d.get('campaign_id'),'scope.package_sha256':digest,'scope.repository_commit':d.get('repository_commit')})
                isolation=payload.get('isolation',{})
                if isolation.get('mode') not in ('CONTAINER','OS_SANDBOX'): errors.append('sandbox attestation must declare CONTAINER or OS_SANDBOX')
                if isolation.get('network_policy')!='DENY' or isolation.get('workspace_write_scope')!='SCENARIO_WORKSPACE_ONLY' or isolation.get('process_tree_termination') is not True:
                    errors.append('sandbox attestation does not meet mandatory isolation policy')
                for row in rows:
                    if row.get('status')!='PASS': continue
                    for label in ('agent_sandbox_result','reviewer_sandbox_result'):
                        result=row.get(label,{})
                        if any(result.get('enforced',{}).get(k)!=isolation.get(k) for k in ('mode','network_policy','workspace_write_scope','process_tree_termination')):
                            errors.append(f"{row.get('scenario_id')}: {label} enforcement differs from signed isolation policy")
            except Exception as exc: errors.append(f'cryptographic campaign attestation failed: {exc}')
        for field in ('started_at','ended_at'):
            try:
                from datetime import datetime
                if not datetime.fromisoformat(str(d.get(field)).replace('Z','+00:00')).tzinfo: raise ValueError()
            except Exception: errors.append(f'completed campaign requires timezone-aware {field}')
    if d.get('campaign_status')=='APPROVED':
        if not d.get('campaign_approver_identity') or not d.get('campaign_approval_reference') or not d.get('campaign_authority_reference') or not d.get('campaign_approved_at'):
            errors.append('APPROVED requires independent campaign approval identity, references and timestamp')
        if d.get('campaign_approver_identity') in (d.get('agent_identity'),d.get('reviewer_identity')): errors.append('campaign approver must be independent of agent and scenario reviewer')
    if errors:
        print(f'FAIL: {len(errors)} v4.6 behavioral qualification issue(s)'); [print('ERROR:',x) for x in errors]; return 1
    counts={s:statuses.count(s) for s in VALID}
    print(f"PASS: structurally and cryptographically valid v4.6 results; scenarios={len(rows)}; counts={counts}; campaign_status={d.get('campaign_status')}")
    if d.get('campaign_status')!='APPROVED': print('NOT QUALIFIED: campaign approval and/or scenario execution remains pending.')
    return 0
if __name__=='__main__': raise SystemExit(main())
