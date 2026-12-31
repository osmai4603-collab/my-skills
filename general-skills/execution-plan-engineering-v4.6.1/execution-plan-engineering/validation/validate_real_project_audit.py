#!/usr/bin/env python3
"""Validate a frozen real-project audit with exact Git provenance and signed independent identities."""
from __future__ import annotations
import argparse, hashlib, json, subprocess, sys
from pathlib import Path
from attestation_security import verify_identity_pair, verify_result_attestation
from release_integrity import verify_git_head
ROOT=Path(__file__).resolve().parents[2]
def main():
    ap=argparse.ArgumentParser(description=__doc__); ap.add_argument('results',type=Path); ap.add_argument('--evidence-root',type=Path); ap.add_argument('--trusted-keys',type=Path); ap.add_argument('--repository-root',type=Path); ap.add_argument('--result-attestation',type=Path); a=ap.parse_args()
    try: d=json.loads(a.results.read_text(encoding='utf-8'))
    except Exception as e: print(f'FAIL: cannot read audit results: {e}'); return 2
    root=(a.evidence_root or a.results.resolve().parent).resolve(); errors=[]
    if d.get('skill_version')!='4.6.0': errors.append('skill_version must be 4.6.0')
    if d.get('campaign_status') not in ('NOT_RUN','PARTIAL','ACCEPTED_PENDING_RELEASE_APPROVAL','REJECTED'): errors.append('invalid campaign_status')
    for ev in d.get('evidence',[]):
        rel=ev.get('path',''); p=Path(rel)
        if not rel or p.is_absolute() or '..' in p.parts or '\\' in rel: errors.append(f'unsafe evidence path {rel}'); continue
        full=(root/p).resolve()
        if root not in full.parents or not full.is_file(): errors.append(f'missing/out-of-root evidence {rel}'); continue
        if hashlib.sha256(full.read_bytes()).hexdigest().lower()!=str(ev.get('sha256','')).lower(): errors.append(f'evidence hash mismatch {rel}')
    completed=d.get('campaign_status') in ('ACCEPTED_PENDING_RELEASE_APPROVAL','REJECTED')
    if completed:
        for f in ('campaign_id','project_id','repository_commit','skill_package_sha256','plan_manifest_path','plan_manifest_sha256','auditor_identity','reviewer_identity','tca_audit_report_path','tca_audit_report_sha256'):
            if not d.get(f): errors.append(f'completed audit requires {f}')
        if d.get('auditor_identity')==d.get('reviewer_identity'): errors.append('auditor and reviewer must be independent identities')
        digest=str(d.get('skill_package_sha256',''))
        if len(digest)!=64: errors.append('completed audit requires 64-character skill_package_sha256')
        else:
            try: int(digest,16)
            except ValueError: errors.append('skill_package_sha256 must be hexadecimal')
        for f in ('started_at','ended_at'):
            try:
                from datetime import datetime
                if not datetime.fromisoformat(str(d.get(f)).replace('Z','+00:00')).tzinfo: raise ValueError()
            except Exception: errors.append(f'completed audit requires timezone-aware {f}')
        if not a.trusted_keys: errors.append('completed audit requires --trusted-keys')
        else:
            try:
                auditor_payload, reviewer_payload = verify_identity_pair(d,root,a.trusted_keys,role_a='INDEPENDENT_AUDITOR',role_b='INDEPENDENT_REVIEWER',
                    identity_a_field='auditor_identity',identity_b_field='reviewer_identity',campaign_id=d.get('campaign_id'),
                    package_sha256=digest,repository_commit=d.get('repository_commit'),ref_names=('auditor','reviewer'))
                if not a.result_attestation: errors.append('completed audit requires --result-attestation signed by an independent qualification reviewer')
                else:
                    verify_result_attestation(a.results,a.result_attestation,a.trusted_keys,result_type='REAL_PROJECT_AUDIT',
                        result_status=d.get('campaign_status'),package_sha256=digest,repository_commit=d.get('repository_commit'),
                        campaign_id=d.get('campaign_id'),forbidden_subjects=[auditor_payload.get('subject',{}),reviewer_payload.get('subject',{})])
            except Exception as exc: errors.append(f'cryptographic auditor/reviewer/result attestation failed: {exc}')
        if not a.repository_root: errors.append('completed audit requires --repository-root for direct Git verification')
        else:
            try:
                actual=verify_git_head(a.repository_root,d.get('repository_commit',''))
                status=subprocess.run(['git','-C',str(a.repository_root.resolve()),'status','--porcelain'],capture_output=True,text=True,timeout=30,check=True).stdout
                if status.strip(): errors.append('audited repository working tree must be clean at review time')
                if actual!=d.get('repository_commit','').lower(): errors.append('repository commit differs from audit record')
            except Exception as exc: errors.append(f'repository provenance verification failed: {exc}')
        try:
            manifest=(root/d['plan_manifest_path']).resolve(); report=(root/d['tca_audit_report_path']).resolve()
            if root not in manifest.parents or root not in report.parents: raise ValueError('manifest/report path escapes evidence root')
            if not manifest.is_file() or not report.is_file(): raise ValueError('manifest or audit report missing')
            if hashlib.sha256(manifest.read_bytes()).hexdigest().lower()!=str(d['plan_manifest_sha256']).lower(): errors.append('frozen plan manifest SHA-256 mismatch')
            if hashlib.sha256(report.read_bytes()).hexdigest().lower()!=str(d['tca_audit_report_sha256']).lower(): errors.append('TCA audit report SHA-256 mismatch')
            auditor=json.loads(report.read_text(encoding='utf-8'))
            if auditor.get('auditor',{}).get('agent_identity')!=d.get('auditor_identity'): errors.append('audit report auditor identity mismatch')
            if auditor.get('auditor',{}).get('reviewer')!=d.get('reviewer_identity'): errors.append('audit report reviewer identity mismatch')
            if d.get('campaign_status')=='ACCEPTED_PENDING_RELEASE_APPROVAL' and auditor.get('decision')!='ACCEPTED': errors.append('campaign marked accepted but TCA report decision is not ACCEPTED')
            if auditor.get('plan_snapshot',{}).get('manifest_sha256')!=d.get('plan_manifest_sha256'): errors.append('audit report does not bind the frozen plan hash')
            cmd=[sys.executable,str(ROOT/'execution-plan-engineering'/'validation'/'validate_tca_audit_report.py'),str(manifest),str(report)]
            res=subprocess.run(cmd,capture_output=True,text=True,timeout=120)
            if res.returncode: errors.append('TCA audit report validator failed: '+res.stdout+res.stderr)
        except Exception as e: errors.append(f'could not validate real project audit: {e}')
    if errors:
        print(f'FAIL: {len(errors)} v4.6 real-project audit issue(s)'); [print('ERROR:',e) for e in errors]; return 1
    print(f"PASS: v4.6 real-project audit evidence valid; status={d.get('campaign_status')}")
    if not completed: print('NOT QUALIFIED: no independent real-project audit has been completed.')
    return 0
if __name__=='__main__': raise SystemExit(main())
