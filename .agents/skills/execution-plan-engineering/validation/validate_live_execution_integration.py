#!/usr/bin/env python3
"""Validate live Execution Safety evidence, signed identities, sandbox proof and Verification Record."""
from __future__ import annotations
import argparse, hashlib, json, subprocess, sys
from pathlib import Path
from attestation_security import load_trust_store, verify_identity_pair, verify_attestation_ref, verify_result_attestation
from release_integrity import verify_git_head
ROOT=Path(__file__).resolve().parents[2]
CHECKS={f'LIVE-{i:03d}' for i in range(1,10)}
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def resolve(root, rel):
    p=Path(rel)
    if p.is_absolute() or '..' in p.parts or '\\' in rel: raise ValueError(f'unsafe relative path: {rel}')
    out=(root/p).resolve()
    if root.resolve() not in out.parents or not out.is_file(): raise ValueError(f'missing/out-of-root file: {rel}')
    return out
def main():
    ap=argparse.ArgumentParser(description=__doc__); ap.add_argument('results',type=Path); ap.add_argument('--evidence-root',type=Path); ap.add_argument('--trusted-keys',type=Path); ap.add_argument('--repository-root',type=Path); ap.add_argument('--result-attestation',type=Path); a=ap.parse_args()
    try: d=json.loads(a.results.read_text(encoding='utf-8'))
    except Exception as e: print(f'FAIL: cannot read integration evidence: {e}'); return 2
    root=(a.evidence_root or a.results.resolve().parent).resolve(); errors=[]; rows=d.get('checks',[]); ids=[x.get('check_id') for x in rows]
    if d.get('skill_version')!='4.6.0': errors.append('skill_version must be 4.6.0')
    if d.get('campaign_status') not in ('NOT_RUN','PARTIAL','PASSED_PENDING_APPROVAL'): errors.append('invalid campaign_status')
    if len(ids)!=len(set(ids)) or set(ids)!=CHECKS: errors.append('LIVE-001..LIVE-009 must each appear exactly once')
    for row in rows:
        if row.get('status') not in ('PASS','FAIL','BLOCKED','NOT_RUN'): errors.append(f"{row.get('check_id')}: invalid status")
        if row.get('status')=='PASS' and not row.get('evidence'): errors.append(f"{row.get('check_id')}: PASS requires evidence")
        for ev in row.get('evidence',[]):
            try:
                p=resolve(root,ev.get('path',''))
                if sha(p).lower()!=str(ev.get('sha256','')).lower(): errors.append(f"{row.get('check_id')}: evidence hash mismatch: {ev.get('path')}")
            except Exception as e: errors.append(f"{row.get('check_id')}: {e}")
    completed=d.get('campaign_status')=='PASSED_PENDING_APPROVAL'
    if completed:
        for f in ('campaign_id','host','host_version','agent_identity','reviewer_identity','repository_commit','skill_package_sha256','plan_manifest_sha256','execution_intake_sha256','execution_record_sha256','verification_record_sha256'):
            if not d.get(f) or d[f]=='NOT_RUN': errors.append(f'pass requires {f}')
        if d.get('agent_identity')==d.get('reviewer_identity'): errors.append('reviewer must be independent from execution agent')
        for field in ('started_at','ended_at'):
            try:
                from datetime import datetime
                if not datetime.fromisoformat(str(d.get(field)).replace('Z','+00:00')).tzinfo: raise ValueError()
            except Exception: errors.append(f'pass requires timezone-aware {field}')
        if any(x.get('status')!='PASS' for x in rows): errors.append('all 9 live integration checks must PASS')
        if d.get('execution_status')!='SUCCEEDED': errors.append('live integration pass requires execution_status=SUCCEEDED')
        if d.get('verification_status')!='PASSED': errors.append('live integration pass requires verification_status=PASSED')
        if not a.trusted_keys: errors.append('completed live integration requires --trusted-keys')
        else:
            try:
                agent_payload, reviewer_payload = verify_identity_pair(d,root,a.trusted_keys,role_a='EXECUTION_AGENT',role_b='INDEPENDENT_REVIEWER',
                    identity_a_field='agent_identity',identity_b_field='reviewer_identity',campaign_id=d.get('campaign_id'),
                    package_sha256=d.get('skill_package_sha256'),repository_commit=d.get('repository_commit'))
                if not a.result_attestation:
                    errors.append('completed live integration requires --result-attestation signed by an independent qualification reviewer')
                else:
                    verify_result_attestation(a.results,a.result_attestation,a.trusted_keys,result_type='LIVE_EXECUTION_INTEGRATION',
                        result_status=d.get('campaign_status'),package_sha256=d.get('skill_package_sha256'),
                        repository_commit=d.get('repository_commit'),campaign_id=d.get('campaign_id'),
                        forbidden_subjects=[agent_payload.get('subject',{}),reviewer_payload.get('subject',{})])
                trust=load_trust_store(a.trusted_keys)
                iso,_=verify_attestation_ref(d.get('isolation_attestation'),root,trust,expected_type='EXECUTION_ISOLATION',expected_role='SANDBOX_CONTROLLER',
                    expected_claims={'scope.campaign_id':d.get('campaign_id'),'scope.package_sha256':d.get('skill_package_sha256'),'scope.repository_commit':d.get('repository_commit')})
                policy=iso.get('isolation',{})
                if policy.get('mode') not in ('CONTAINER','OS_SANDBOX') or policy.get('network_policy')!='DENY' or policy.get('workspace_write_scope')!='SCENARIO_WORKSPACE_ONLY' or policy.get('process_tree_termination') is not True:
                    errors.append('live integration sandbox attestation does not meet mandatory isolation policy')
            except Exception as exc: errors.append(f'cryptographic live identity/isolation attestation failed: {exc}')
        if not a.repository_root: errors.append('completed live integration requires --repository-root for direct Git verification')
        else:
            try:
                actual=verify_git_head(a.repository_root,d.get('repository_commit',''))
                status=subprocess.run(['git','-C',str(a.repository_root.resolve()),'status','--porcelain'],capture_output=True,text=True,timeout=30,check=True).stdout
                if status.strip(): errors.append('live integration repository working tree must be clean at validation time')
                if actual!=str(d.get('repository_commit','')).lower(): errors.append('actual Git HEAD differs from live integration repository_commit')
            except Exception as exc: errors.append(f'live integration Git provenance verification failed: {exc}')
        for f in ('execution_intake_path','execution_record_path','verification_record_path','plan_manifest_path','bundle_root','verification_evidence_index_path'):
            if not d.get(f): errors.append(f'pass requires {f}')
        if not errors:
            try:
                bundle_rel=Path(d['bundle_root'])
                if bundle_rel.is_absolute() or '..' in bundle_rel.parts or '\\' in d['bundle_root']:
                    raise ValueError('unsafe bundle_root')
                bundle=(root/bundle_rel).resolve()
                if root not in bundle.parents or not bundle.is_dir(): raise ValueError('bundle_root missing/outside evidence root')
                manifest=resolve(bundle,d['plan_manifest_path'])
                intake=resolve(root,d['execution_intake_path']); record=resolve(root,d['execution_record_path']); verification=resolve(root,d['verification_record_path'])
                if sha(manifest).lower()!=str(d.get('plan_manifest_sha256')).lower(): errors.append('plan manifest SHA-256 mismatch')
                if sha(intake).lower()!=str(d.get('execution_intake_sha256')).lower(): errors.append('TCA intake SHA-256 mismatch')
                if sha(record).lower()!=str(d.get('execution_record_sha256')).lower(): errors.append('execution record SHA-256 mismatch')
                if sha(verification).lower()!=str(d.get('verification_record_sha256')).lower(): errors.append('verification record SHA-256 mismatch')
                intake_validator=ROOT/'execution-safety'/'validation'/'validate_tca_intake.py'
                record_validator=ROOT/'execution-safety'/'validation'/'validate_execution_record.py'
                bundle_validator=ROOT/'execution-plan-engineering'/'validation'/'validate_contract_bundle.py'
                vr_validator=ROOT/'execution-plan-engineering'/'validation'/'validate_verification_record.py'
                commands=[
                    [sys.executable,str(intake_validator),str(intake),'--bundle-root',str(bundle)],
                    [sys.executable,str(record_validator),str(intake),str(record),'--bundle-root',str(bundle),'--repository-root',str(a.repository_root),'--attestation-root',str(root),'--trusted-keys',str(a.trusted_keys)],
                    [sys.executable,str(bundle_validator),str(manifest)],
                    [sys.executable,str(vr_validator),'--verification-record',str(verification),'--execution-record',str(record),
                     '--bundle-root',str(bundle),'--manifest',str(manifest),'--evidence-root',str(root),
                     '--evidence-index',d['verification_evidence_index_path'],'--expected-verifier',d['reviewer_identity']]
                ]
                for cmd in commands:
                    run=subprocess.run(cmd,capture_output=True,text=True,timeout=120)
                    if run.returncode!=0: errors.append('validator failed: '+' '.join(cmd[1:])+'\n'+run.stdout+run.stderr)
                vr=json.loads(verification.read_text(encoding='utf-8'))
                if vr.get('verification_status')!='PASSED': errors.append('Verification Record status is not PASSED')
            except Exception as e: errors.append(f'live TCA/Verification Record validation could not complete: {e}')
    if errors:
        print(f'FAIL: {len(errors)} live integration issue(s)'); [print('ERROR:',e) for e in errors]; return 1
    print(f"PASS: v4.6 live-integration evidence structure valid; status={d.get('campaign_status')}")
    if not completed: print('NOT QUALIFIED: no live agent execution campaign has passed.')
    return 0
if __name__=='__main__': raise SystemExit(main())
