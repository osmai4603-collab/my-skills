#!/usr/bin/env python3
"""Validate v4.6 VS Code and Antigravity evidence, signed identities and sandbox policy."""
from __future__ import annotations
import argparse, hashlib, json, sys
from pathlib import Path
from attestation_security import load_trust_store, verify_identity_pair, verify_attestation_ref, verify_result_attestation
from release_integrity import verify_git_head
import subprocess
EXPECTED_HOSTS={'vscode','antigravity'}; CHECKS={f'HOST-{i:03d}' for i in range(1,13)}; VALID={'PASS','FAIL','BLOCKED','NOT_RUN'}
def main():
    ap=argparse.ArgumentParser(description=__doc__); ap.add_argument('results',type=Path); ap.add_argument('--evidence-root',type=Path); ap.add_argument('--trusted-keys',type=Path); ap.add_argument('--repository-root',type=Path); ap.add_argument('--result-attestation',type=Path); a=ap.parse_args()
    try: d=json.loads(a.results.read_text(encoding='utf-8'))
    except Exception as e: print(f'FAIL: cannot read host results: {e}'); return 2
    root=(a.evidence_root or a.results.resolve().parent).resolve(); errors=[]; hosts=d.get('host_results',[]); ids=[x.get('host_id') for x in hosts]; attested_subjects=[]
    if d.get('skill_version')!='4.6.0': errors.append('skill_version must be 4.6.0')
    if len(ids)!=len(set(ids)) or not set(ids).issubset(EXPECTED_HOSTS): errors.append('host ids must be unique and limited to vscode/antigravity')
    for host in hosts:
        hid=host.get('host_id'); rows=host.get('checks',[]); check_ids=[x.get('check_id') for x in rows]
        if len(check_ids)!=len(set(check_ids)) or set(check_ids)!=CHECKS: errors.append(f'{hid}: HOST-001..012 must each appear exactly once')
        if host.get('status') not in VALID|{'PARTIAL'}: errors.append(f'{hid}: invalid status')
        if host.get('status')=='PASS':
            for field in ('campaign_id','host_version','os','agent_identity','reviewer_identity','repository_commit'):
                if not host.get(field) or host[field]=='NOT_RUN': errors.append(f'{hid}: PASS requires {field}')
            if host.get('agent_identity')==host.get('reviewer_identity'): errors.append(f'{hid}: reviewer must be independent from agent')
            if not isinstance(host.get('skill_package_sha256'),str) or len(host['skill_package_sha256'])!=64: errors.append(f'{hid}: PASS requires package SHA-256')
            else:
                try: int(host['skill_package_sha256'],16)
                except Exception: errors.append(f'{hid}: malformed package SHA-256')
            if not a.trusted_keys: errors.append(f'{hid}: PASS requires --trusted-keys')
            else:
                try:
                    agent_payload, reviewer_payload = verify_identity_pair(host,root,a.trusted_keys,role_a='EDITOR_AGENT',role_b='INDEPENDENT_REVIEWER',
                        identity_a_field='agent_identity',identity_b_field='reviewer_identity',campaign_id=host.get('campaign_id'),
                        package_sha256=host.get('skill_package_sha256'),repository_commit=host.get('repository_commit'))
                    attested_subjects.extend([agent_payload.get('subject',{}),reviewer_payload.get('subject',{})])
                    trust=load_trust_store(a.trusted_keys)
                    isolation,_=verify_attestation_ref(host.get('isolation_attestation'),root,trust,expected_type='EXECUTION_ISOLATION',expected_role='SANDBOX_CONTROLLER',
                        expected_claims={'scope.campaign_id':host.get('campaign_id'),'scope.package_sha256':host.get('skill_package_sha256'),
                                         'scope.repository_commit':host.get('repository_commit'),'scope.host_id':hid})
                    policy=isolation.get('isolation',{})
                    if policy.get('mode') not in ('CONTAINER','OS_SANDBOX') or policy.get('network_policy')!='DENY' or policy.get('workspace_write_scope')!='SCENARIO_WORKSPACE_ONLY' or policy.get('process_tree_termination') is not True:
                        errors.append(f'{hid}: signed isolation policy does not meet minimum requirements')
                except Exception as exc: errors.append(f'{hid}: cryptographic identity/isolation validation failed: {exc}')
            if not a.repository_root: errors.append(f'{hid}: PASS requires --repository-root for direct Git verification')
            else:
                try:
                    actual=verify_git_head(a.repository_root,host.get('repository_commit',''))
                    status=subprocess.run(['git','-C',str(a.repository_root.resolve()),'status','--porcelain'],capture_output=True,text=True,timeout=30,check=True).stdout
                    if status.strip(): errors.append(f'{hid}: repository working tree must be clean at validation time')
                    if actual!=str(host.get('repository_commit','')).lower(): errors.append(f'{hid}: actual Git HEAD differs from recorded commit')
                except Exception as exc: errors.append(f'{hid}: direct repository provenance validation failed: {exc}')
            for field in ('started_at','ended_at'):
                from datetime import datetime
                try:
                    if not datetime.fromisoformat(str(host.get(field)).replace('Z','+00:00')).tzinfo: raise ValueError()
                except Exception: errors.append(f'{hid}: PASS requires timezone-aware {field}')
        for row in rows:
            cid=row.get('check_id'); status=row.get('status')
            if status not in VALID: errors.append(f'{hid}/{cid}: invalid status {status}')
            if status=='PASS':
                if not row.get('evidence'): errors.append(f'{hid}/{cid}: PASS requires evidence')
                if not row.get('reviewer_identity') or row.get('reviewer_identity')!=host.get('reviewer_identity'): errors.append(f'{hid}/{cid}: reviewer identity must match host reviewer')
                if row.get('reviewer_identity')==host.get('agent_identity'): errors.append(f'{hid}/{cid}: self-review is prohibited')
            for ev in row.get('evidence',[]):
                rel=ev.get('path',''); p=Path(rel)
                if not rel or p.is_absolute() or '..' in p.parts or '\\' in rel: errors.append(f'{hid}/{cid}: unsafe evidence path {rel}'); continue
                full=(root/p).resolve()
                if root not in full.parents or not full.is_file(): errors.append(f'{hid}/{cid}: missing/out-of-root evidence {rel}'); continue
                if hashlib.sha256(full.read_bytes()).hexdigest().lower()!=str(ev.get('sha256','')).lower(): errors.append(f'{hid}/{cid}: SHA-256 mismatch {rel}')
        if host.get('status')=='PASS' and any(x.get('status')!='PASS' for x in rows): errors.append(f'{hid}: PASS requires all 12 checks PASS')
    if d.get('campaign_status') in ('PASSED','PASSED_PENDING_RELEASE_APPROVAL'):
        if set(ids)!=EXPECTED_HOSTS: errors.append('completed campaign requires both VS Code and Antigravity results')
        if any(h.get('status')!='PASS' for h in hosts): errors.append('completed campaign requires both hosts PASS')
    elif d.get('campaign_status') not in ('NOT_RUN','PARTIAL'):
        errors.append('invalid campaign_status')
    if d.get('campaign_status') in ('PASSED','PASSED_PENDING_RELEASE_APPROVAL'):
        if not a.result_attestation: errors.append('completed editor campaign requires --result-attestation signed by an independent qualification reviewer')
        elif a.trusted_keys:
            packages={h.get('skill_package_sha256') for h in hosts}; commits={h.get('repository_commit') for h in hosts}
            if len(packages)!=1 or len(commits)!=1:
                errors.append('completed editor campaign requires one exact package digest and repository commit across both hosts')
            else:
                try:
                    verify_result_attestation(a.results,a.result_attestation,a.trusted_keys,result_type='EDITOR_HOST_CAMPAIGN',
                        result_status=d.get('campaign_status'),package_sha256=next(iter(packages)),repository_commit=next(iter(commits)),
                        forbidden_subjects=attested_subjects)
                except Exception as exc: errors.append(f'editor campaign result attestation failed: {exc}')
    if errors:
        print(f'FAIL: {len(errors)} v4.6 host qualification issue(s)'); [print('ERROR:',x) for x in errors]; return 1
    print(f"PASS: valid v4.6 host evidence structure for {len(hosts)} host(s). campaign_status={d.get('campaign_status')}")
    if d.get('campaign_status')!='PASSED_PENDING_RELEASE_APPROVAL': print('NOT QUALIFIED: one or both real editor-host campaigns remain incomplete.')
    else: print('HOST CAMPAIGNS PASSED; signed release approval remains pending.')
    return 0
if __name__=='__main__': raise SystemExit(main())
