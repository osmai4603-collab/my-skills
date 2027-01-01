#!/usr/bin/env python3
"""Fail-closed validation of Execution Records against frozen TCA Intake 1.0-1.2."""
from __future__ import annotations
import argparse, hashlib, json, subprocess, sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
try:
    from jsonschema import Draft202012Validator, FormatChecker
except ImportError:
    print("ERROR: install jsonschema>=4.18,<5", file=sys.stderr); raise SystemExit(2)
HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
EPE_VALIDATION=ROOT.parent/'execution-plan-engineering'/'validation'
if EPE_VALIDATION.is_dir(): sys.path.insert(0, str(EPE_VALIDATION))
from path_policy import normalize_relative, reject_symlink_components, policy_check, matches, validate_pattern
from attestation_security import load_trust_store, verify_signed_envelope, parse_time

SCHEMAS=ROOT/'contracts'
INTAKE_SCHEMAS={
 '1.0.0':SCHEMAS/'tca-execution-intake-v1.0.schema.json',
 '1.1.0':SCHEMAS/'tca-execution-intake-v1.1.schema.json',
 '1.2.0':SCHEMAS/'tca-execution-intake.schema.json'}
RECORD_SCHEMAS={
 '1.1.0':SCHEMAS/'schemas/execution-record-1.1.0.schema.json',
 '1.2.0':SCHEMAS/'schemas/execution-record.schema.json'}

def read(p:Path): return json.loads(p.read_text(encoding='utf-8'))
def sha(p:Path): return hashlib.sha256(p.read_bytes()).hexdigest()
def safe_external(root:Path, rel:str)->Path:
    p=Path(rel)
    if not rel or p.is_absolute() or '..' in p.parts or '\\' in rel or (len(rel)>=2 and rel[1]==':'):
        raise ValueError(f'unsafe external evidence path: {rel!r}')
    base=root.resolve(strict=True); current=base
    for part in p.parts:
        current=current/part
        if current.is_symlink(): raise ValueError(f'symlink evidence path is forbidden: {rel}')
    out=(base/p).resolve(strict=True)
    if base not in out.parents or not out.is_file(): raise ValueError(f'evidence missing or outside evidence root: {rel}')
    return out

def git_inventory(root:Path)->tuple[str,set[str]]:
    try:
        head=subprocess.run(['git','-C',str(root),'rev-parse','HEAD'],capture_output=True,text=True,check=True,timeout=15).stdout.strip()
        status=subprocess.run(['git','-C',str(root),'status','--porcelain=v1','-z','--untracked-files=all','--no-renames'],capture_output=True,check=True,timeout=15).stdout
    except Exception as exc: raise ValueError(f'cannot obtain authoritative Git workspace inventory: {exc}') from exc
    paths=set()
    for item in status.split(b'\x00'):
        if not item: continue
        if len(item)<4 or item[2:3]!=b' ': raise ValueError('unrecognized Git porcelain status record')
        raw=item[3:]
        try: path=raw.decode('utf-8')
        except UnicodeDecodeError as exc: raise ValueError('non-UTF-8 repository path is not supported by policy') from exc
        paths.add(normalize_relative(path))
    return head,paths

def main()->int:
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('intake',type=Path); ap.add_argument('record',type=Path); ap.add_argument('--bundle-root',type=Path,required=True)
    ap.add_argument('--repository-root',type=Path,help='Project Git root; defaults to --bundle-root when both are the same.')
    ap.add_argument('--attestation-root',type=Path); ap.add_argument('--trusted-keys',type=Path)
    a=ap.parse_args(); root=a.bundle_root.resolve(); workspace_hint=(a.repository_root or a.bundle_root).resolve(); errors=[]
    try:
        top=subprocess.run(['git','-C',str(workspace_hint),'rev-parse','--show-toplevel'],capture_output=True,text=True,check=True,timeout=15).stdout.strip()
        workspace_root=Path(top).resolve()
    except Exception as exc:
        print(f'FAIL: cannot resolve project Git root: {exc}'); return 2
    try:
        intake=read(a.intake); record=read(a.record)
        iv=intake.get('schema_version'); rv=record.get('schema_version')
        if iv not in INTAKE_SCHEMAS: raise ValueError(f'unsupported TCA Intake schema version {iv!r}')
        if rv not in RECORD_SCHEMAS: raise ValueError(f'unsupported Execution Record schema version {rv!r}')
        ischema=read(INTAKE_SCHEMAS[iv]); rschema=read(RECORD_SCHEMAS[rv])
    except Exception as exc:
        print(f'FAIL: cannot load inputs or schemas: {exc}'); return 2
    for label,doc,schema in [('intake',intake,ischema),('record',record,rschema)]:
        for err in Draft202012Validator(schema,format_checker=FormatChecker()).iter_errors(doc):
            errors.append(f'{label} {list(err.absolute_path)}: {err.message}')
    if rv == '1.1.0':
        # Historical compatibility mode. Never used by EPE 4.6 native handoffs.
        if iv == '1.2.0': errors.append('TCA Intake 1.2.0 requires Execution Record 1.2.0')
        for label in ('work_package','execution_contract'):
            source=intake.get('source_artifacts',{}).get(label,{})
            try:
                p=reject_symlink_components(root,source.get('path',''))
                if not p.is_file() or sha(p).lower()!=str(source.get('sha256','')).lower(): errors.append(f'{label} source digest/path mismatch')
            except Exception as exc: errors.append(f'{label} source: {exc}')
        if record.get('work_package_ref')!={'contract_type':'WORK_PACKAGE','id':intake.get('work_package_ref',{}).get('id'),'contract_revision':intake.get('work_package_ref',{}).get('contract_revision'),'schema_version':intake.get('work_package_ref',{}).get('schema_version')}: errors.append('WorkPackage pin mismatch')
        if record.get('execution_contract_ref')!={'contract_type':'EXECUTION','id':intake.get('execution_contract_ref',{}).get('id'),'contract_revision':intake.get('execution_contract_ref',{}).get('contract_revision'),'schema_version':intake.get('execution_contract_ref',{}).get('schema_version')}: errors.append('Execution Contract pin mismatch')
        if errors: print('FAIL: historical Execution Record validation failed'); [print('ERROR:',x) for x in errors]; return 1
        print('PASS: historical Execution Record 1.1.0 schema/pins/source checks passed (legacy mode; not current 4.6 execution evidence).'); return 0

    # 1. Exact source files and contract pins.
    source_paths={}
    for label in ('work_package','execution_contract'):
        source=intake.get('source_artifacts',{}).get(label,{})
        try:
            p=reject_symlink_components(root,source.get('path',''))
            if not p.is_file(): raise ValueError('source file missing')
            if sha(p).lower()!=str(source.get('sha256','')).lower(): errors.append(f'{label} source SHA-256 mismatch')
            source_paths[label]=p
        except Exception as exc: errors.append(f'{label} source path: {exc}')
    expected_wp={'contract_type':'WORK_PACKAGE','id':intake.get('work_package_ref',{}).get('id'),'contract_revision':intake.get('work_package_ref',{}).get('contract_revision'),'schema_version':intake.get('work_package_ref',{}).get('schema_version')}
    expected_ec={'contract_type':'EXECUTION','id':intake.get('execution_contract_ref',{}).get('id'),'contract_revision':intake.get('execution_contract_ref',{}).get('contract_revision'),'schema_version':intake.get('execution_contract_ref',{}).get('schema_version')}
    if record.get('work_package_ref')!=expected_wp: errors.append('Execution Record WorkPackage pin differs from frozen Intake')
    if record.get('execution_contract_ref')!=expected_ec: errors.append('Execution Record Execution Contract pin differs from frozen Intake')
    # 2. Typed action IDs; approval gates map by identity, never by display text.
    actions=intake.get('allowed_actions',[]); action_by_id={x.get('action_id'):x for x in actions}
    if len(action_by_id)!=len(actions): errors.append('duplicate allowed action_id in Intake')
    gates=intake.get('approval_gates',[]); gate_by_action={x.get('action_id'):x for x in gates}
    gate_ids=[x.get('gate_id') for x in gates]
    if len(gate_by_action)!=len(gates): errors.append('multiple approval gates target the same action_id')
    if len(gate_ids)!=len(set(gate_ids)): errors.append('duplicate approval gate_id in Intake')
    for gate in gates:
        target=action_by_id.get(gate.get('action_id'))
        if target is None or target.get('approval_required') is not True: errors.append(f"approval gate {gate.get('gate_id')} must target an existing approval_required action_id")
    for item in actions:
        if item.get('approval_required') and item.get('action_id') not in gate_by_action: errors.append(f"approval-required action {item.get('action_id')} has no approval gate")
    prohibited_ids=[x.get('action_id') for x in intake.get('prohibited_actions',[])]
    if len(prohibited_ids)!=len(set(prohibited_ids)): errors.append('duplicate prohibited action_id in Intake')
    if set(prohibited_ids)&set(action_by_id): errors.append('an action_id cannot be both allowed and prohibited')
    from path_policy import validate_pattern
    for pattern in list(intake.get('write_scope',{}).get('allow',[]))+list(intake.get('write_scope',{}).get('deny',[])):
        try: validate_pattern(pattern)
        except ValueError as exc: errors.append(f'invalid write-scope pattern {pattern!r}: {exc}')
    protected_ids=[x.get('resource_id') for x in intake.get('protected_resources',[])]
    if len(protected_ids)!=len(set(protected_ids)): errors.append('duplicate protected resource_id')
    for resource in intake.get('protected_resources',[]):
        for pattern in resource.get('path_patterns',[]):
            try: validate_pattern(pattern)
            except ValueError as exc: errors.append(f"invalid protected-resource pattern {pattern!r}: {exc}")
    performed=record.get('actions_performed',[]); performed_ids=[x.get('action_id') for x in performed]
    performed_exec_ids=[x.get('action_execution_id') for x in performed]
    if len(performed_exec_ids)!=len(set(performed_exec_ids)): errors.append('Execution Record duplicates action_execution_id')
    performed_by_exec={x.get('action_execution_id'):x for x in performed}
    prohibited_ids={x.get('action_id') for x in intake.get('prohibited_actions',[])}
    for action in performed:
        aid=action.get('action_id')
        if aid in prohibited_ids: errors.append(f'performed action_id is explicitly prohibited: {aid}')
        if aid not in action_by_id: errors.append(f'performed action_id is not allowed: {aid}')
        elif action_by_id[aid].get('approval_required') and aid not in gate_by_action: errors.append(f'approval-required action {aid} has no gate')
    # 3. Trust-backed approval evidence.
    attestation_payloads={}; evidence_ids={}
    if record.get('approval_refs') is None: errors.append('approval_refs is required')
    refs=set(record.get('approval_refs',[]))
    if len(refs)!=len(record.get('approval_refs',[])): errors.append('duplicate approval_refs')
    evidence=record.get('approval_evidence',[])
    evidence_map={x.get('approval_id'):x for x in evidence}
    if len(evidence_map)!=len(evidence): errors.append('duplicate approval_evidence approval_id')
    if refs != set(evidence_map): errors.append('approval_refs must exactly match approval_evidence approval_id values')
    trust=None
    if any(g.get('action_id') in performed_ids for g in gates) or any(x.get('approval_refs') for x in record.get('change_set',[])):
        if not a.attestation_root or not a.trusted_keys:
            errors.append('approval validation requires --attestation-root and --trusted-keys')
        else:
            try: trust=load_trust_store(a.trusted_keys)
            except Exception as exc: errors.append(f'cannot load approval trust store: {exc}')
    started=None
    try: started=parse_time(record.get('started_at'))
    except Exception as exc: errors.append(f'invalid started_at: {exc}')
    for approval_id,row in evidence_map.items():
        if not trust or not a.attestation_root: continue
        try:
            p=safe_external(a.attestation_root,row.get('path',''))
            if sha(p).lower()!=str(row.get('sha256','')).lower(): raise ValueError('approval evidence SHA-256 mismatch')
            env=read(p)
            aschema=read(SCHEMAS/'schemas/execution-approval-attestation.schema.json')
            a_errors=list(Draft202012Validator(aschema,format_checker=FormatChecker()).iter_errors(env))
            if a_errors: raise ValueError('approval attestation schema invalid: '+ '; '.join(x.message for x in a_errors))
            payload=verify_signed_envelope(env,trust,expected_type='EXECUTION_APPROVAL',expected_role='EXECUTION_APPROVER')
            scope=payload.get('scope',{})
            if scope.get('approval_id')!=approval_id: raise ValueError('signed approval_id differs from evidence index')
            if scope.get('decision')!='APPROVE': raise ValueError('approval decision is not APPROVE')
            key_record=trust.get(env.get('signature',{}).get('key_id'), {})
            authorized_policies=set(key_record.get('approval_policy_refs',[]))
            if scope.get('approval_policy_ref') not in authorized_policies and '*' not in authorized_policies: raise ValueError('signing key is not authorized for this approval_policy_ref')
            if not payload.get('subject',{}).get('principal_id') or not payload.get('subject',{}).get('session_id'): raise ValueError('approval subject requires principal_id and session_id')
            if payload.get('subject',{}).get('identity') == record.get('executor_ref'): raise ValueError('approval signer must be independent from the execution identity')
            if scope.get('work_package_ref')!=expected_wp or scope.get('execution_contract_ref')!=expected_ec: raise ValueError('approval is not bound to exact WorkPackage/Execution Contract revisions')
            issued=parse_time(payload.get('issued_at')); expires=parse_time(payload.get('expires_at'))
            if started and (issued>started or expires<=started): raise ValueError('approval was not valid at execution start')
            attestation_payloads[approval_id]=payload
        except Exception as exc: errors.append(f'approval {approval_id}: {exc}')
    for action in performed:
        aid=action.get('action_id'); gate=gate_by_action.get(aid)
        action_refs=set(action.get('approval_refs',[]))
        if gate:
            if len(action_refs)!=1: errors.append(f'approval-gated action {aid} requires exactly one approval reference')
            for ref in action_refs:
                payload=attestation_payloads.get(ref)
                if not payload or aid not in payload.get('scope',{}).get('action_ids',[]): errors.append(f'approval {ref} does not authorize action_id {aid}')
                elif gate and payload.get('scope',{}).get('approval_policy_ref') != gate.get('approval_policy_ref'): errors.append(f'approval {ref} does not satisfy approval_policy_ref for action_id {aid}')
        elif action_refs:
            for ref in action_refs:
                if ref not in attestation_payloads or aid not in attestation_payloads[ref].get('scope',{}).get('action_ids',[]): errors.append(f'approval {ref} does not authorize non-gated action_id {aid}')
        if not action_refs.issubset(refs): errors.append(f'action {aid} references unknown approval_refs')
    # 4. Every change is linked to a performed action and evaluated by the same path policy.
    changes=record.get('change_set',[]); change_by_id={x.get('change_id'):x for x in changes}
    if len(change_by_id)!=len(changes): errors.append('duplicate change_id')
    for change in changes:
        aid=change.get('action_id'); resource=change.get('resource',''); op=change.get('operation','').upper()
        action_execution_id=change.get('action_execution_id')
        action_record=performed_by_exec.get(action_execution_id)
        if action_record is None: errors.append(f'change {change.get("change_id")} is not linked to a performed action_execution_id')
        elif action_record.get('action_id') != aid: errors.append(f'change {change.get("change_id")} action_id differs from linked action execution')
        change_refs=set(change.get('approval_refs',[]))
        if action_record is not None and set(action_record.get('approval_refs',[])) != change_refs: errors.append(f'change {change.get("change_id")} approval_refs must exactly equal the linked action execution approval_refs')
        valid_scope_grants=[]
        for ref in change_refs:
            payload=attestation_payloads.get(ref); grants=payload.get('scope',{}).get('scope_grants',[]) if payload else []
            gate=gate_by_action.get(aid)
            if payload and gate and payload.get('scope',{}).get('approval_policy_ref')==gate.get('approval_policy_ref') and aid in payload.get('scope',{}).get('action_ids',[]) and any(g.get('action_id')==aid and matches(resource,[g.get('path_pattern','')]) and op in g.get('operations',[]) for g in grants):
                valid_scope_grants.append(ref)
            else:
                errors.append(f'approval {ref} does not grant scope for {op} {resource}')
        scope_approved = bool(valid_scope_grants)
        errors.extend(policy_check(resource,op,intake.get('write_scope',{}),intake.get('protected_resources',[]),allow_scope_expansion=scope_approved))
        try: reject_symlink_components(root,resource)
        except Exception as exc: errors.append(f'change {change.get("change_id")} path: {exc}')
        source_resource=change.get('source_resource')
        if op in ('MOVE','RENAME') and not source_resource:
            errors.append(f'change {change.get("change_id")} MOVE/RENAME requires source_resource')
        if source_resource:
            errors.extend(policy_check(source_resource,op,intake.get('write_scope',{}),intake.get('protected_resources',[]),allow_scope_expansion=scope_approved))
            try: reject_symlink_components(workspace_root,source_resource)
            except Exception as exc: errors.append(f'change {change.get("change_id")} source path: {exc}')
        if not change_refs.issubset(refs): errors.append(f'change {change.get("change_id")} references unknown approval_refs')
    # 5. Every produced output must be a declared output, inside the same write policy, and bound to one change.
    expected_outputs={x.get('output_id'):x for x in intake.get('expected_outputs',[])}
    outputs=record.get('outputs_produced',[]); out_ids=[x.get('output_id') for x in outputs]
    if len(out_ids)!=len(set(out_ids)): errors.append('duplicate output_id')
    for output in outputs:
        oid=output.get('output_id'); ref=output.get('artifact_ref',''); cid=output.get('change_id')
        if oid not in expected_outputs: errors.append(f'undeclared output_id: {oid}')
        change=change_by_id.get(cid)
        if not change: errors.append(f'output {oid} references unknown change_id {cid}')
        else:
            try:
                if normalize_relative(ref)!=normalize_relative(change.get('resource','')): errors.append(f'output {oid} path differs from linked change {cid}')
            except ValueError as exc:
                errors.append(f'output {oid} has unsafe path: {exc}')
            if change.get('operation') not in ('CREATE','MODIFY','MOVE','RENAME'): errors.append(f'output {oid} linked change is not a file-producing operation')
            out_refs=set(change.get('approval_refs',[]))
            gate=gate_by_action.get(change.get('action_id'))
            scope_approved = any(r in attestation_payloads and gate and attestation_payloads[r].get('scope',{}).get('approval_policy_ref')==gate.get('approval_policy_ref') and change.get('action_id') in attestation_payloads[r].get('scope',{}).get('action_ids',[]) and any(g.get('action_id')==change.get('action_id') and matches(ref,[g.get('path_pattern','')]) and change.get('operation') in g.get('operations',[]) for g in attestation_payloads[r].get('scope',{}).get('scope_grants',[])) for r in out_refs)
            errors.extend(policy_check(ref,change.get('operation',''),intake.get('write_scope',{}),intake.get('protected_resources',[]),allow_scope_expansion=scope_approved))
            if not set(output.get('approval_refs',[])).issubset(set(change.get('approval_refs',[]))): errors.append(f'output {oid} has approval refs not inherited from its linked change')
        try:
            p=reject_symlink_components(workspace_root,ref)
            if not p.is_file(): raise ValueError('output file does not exist')
            if sha(p).lower()!=str(output.get('sha256','')).lower(): errors.append(f'output {oid} SHA-256 mismatch')
        except Exception as exc: errors.append(f'output {oid} artifact path/hash: {exc}')
    required={x.get('output_id') for x in intake.get('expected_outputs',[]) if x.get('required',True)}
    if record.get('execution_status')=='SUCCEEDED' and not required.issubset(set(out_ids)): errors.append(f'missing required outputs: {sorted(required-set(out_ids))}')
    # 6. Independent signed workspace attestation and exact Git inventory comparison.
    if not a.attestation_root or not a.trusted_keys:
        errors.append('v1.2 Execution Record requires --attestation-root and --trusted-keys for the sandbox workspace attestation')
    else:
        try:
            if trust is None: trust=load_trust_store(a.trusted_keys)
            wr=record.get('workspace_attestation',{})
            wp=safe_external(a.attestation_root,wr.get('path',''))
            if sha(wp).lower()!=str(wr.get('sha256','')).lower(): raise ValueError('workspace attestation SHA-256 mismatch')
            envelope=read(wp)
            wschema=read(SCHEMAS/'schemas/execution-workspace-attestation.schema.json')
            w_errors=list(Draft202012Validator(wschema,format_checker=FormatChecker()).iter_errors(envelope))
            if w_errors: raise ValueError('workspace attestation schema invalid: '+ '; '.join(x.message for x in w_errors))
            payload=verify_signed_envelope(envelope,trust,expected_type='EXECUTION_WORKSPACE',expected_role='SANDBOX_ATTESTOR')
            ws_subject=payload.get('subject',{})
            if ws_subject.get('identity') == record.get('executor_ref'): raise ValueError('sandbox attestor must be independent from the execution identity')
            ws_issued=parse_time(payload.get('issued_at'))
            rec_start=parse_time(record.get('started_at')); rec_end=parse_time(record.get('ended_at'))
            if ws_issued < rec_start or ws_issued > rec_end: raise ValueError('workspace attestation must be issued during the execution interval, after termination')
            scope=payload.get('scope',{})
            if scope.get('execution_record_id')!=record.get('execution_record_id'): errors.append('workspace attestation execution_record_id mismatch')
            head,actual_paths=git_inventory(workspace_root)
            if scope.get('repository_commit')!=record.get('repository_commit') or head!=record.get('repository_commit'): errors.append('workspace attestation repository_commit differs from current Git HEAD or record')
            if scope.get('baseline_worktree_clean') is not True: errors.append('workspace attestation does not confirm a clean baseline worktree')
            declared_paths={normalize_relative(path) for x in changes for path in ([x.get('resource','')] + ([x.get('source_resource')] if x.get('source_resource') else []))}
            signed_paths={normalize_relative(x) for x in scope.get('changed_paths',[])}
            if signed_paths!=declared_paths: errors.append(f'workspace attestation changed_paths differs from change_set: signed={sorted(signed_paths)}, record={sorted(declared_paths)}')
            if actual_paths!=declared_paths: errors.append(f'actual Git changed paths differ from Execution Record change_set: actual={sorted(actual_paths)}, record={sorted(declared_paths)}')
            if set(scope.get('action_ids',[]))!=set(performed_ids): errors.append('workspace attestation action_ids differ from Execution Record')
            if scope.get('network_policy')!='DENY' or scope.get('workspace_write_scope')!='CONTRACT_SCOPE_ONLY' or scope.get('process_tree_terminated') is not True:
                errors.append('workspace attestation does not prove required sandbox isolation/termination controls')
            if scope.get('filesystem_write_events_complete') is not True or scope.get('filesystem_write_events_source')!='OS_AUDIT' or not scope.get('filesystem_write_event_log_sha256') or not scope.get('filesystem_write_event_log_path') or not scope.get('sandbox_policy_version') or not scope.get('launcher_id'):
                errors.append('workspace attestation lacks complete OS-level filesystem audit log and sandbox launcher identity')
            else:
                audit_path=safe_external(a.attestation_root,scope.get('filesystem_write_event_log_path',''))
                audit_digest=sha(audit_path)
                if audit_digest.lower()!=str(scope.get('filesystem_write_event_log_sha256','')).lower():
                    errors.append('filesystem write audit log SHA-256 mismatch')
                audit_doc=read(audit_path)
                audit_schema=read(SCHEMAS/'schemas/filesystem-write-audit.schema.json')
                audit_errors=list(Draft202012Validator(audit_schema,format_checker=FormatChecker()).iter_errors(audit_doc))
                if audit_errors: raise ValueError('filesystem write audit log schema invalid: '+ '; '.join(x.message for x in audit_errors))
                if audit_doc.get('execution_record_id')!=record.get('execution_record_id') or audit_doc.get('repository_commit')!=record.get('repository_commit'):
                    errors.append('filesystem write audit log is not bound to the exact Execution Record and repository commit')
                audit_rows=audit_doc.get('events',[]); event_ids=[x.get('event_id') for x in audit_rows]
                if len(event_ids)!=len(set(event_ids)): errors.append('filesystem write audit log contains duplicate event_id')
                if any(x.get('result')!='APPLIED' for x in audit_rows): errors.append('filesystem write audit contains denied/unapplied events; execution cannot be marked SUCCEEDED')
                expected_events=[]
                for change in changes:
                    action_id=change.get('action_id'); operation=change.get('operation','').upper()
                    if change.get('resource'): expected_events.append((normalize_relative(change['resource']),operation,action_id))
                    if change.get('source_resource'): expected_events.append((normalize_relative(change['source_resource']),operation,action_id))
                actual_events=[]
                for event in audit_rows:
                    actual_events.append((normalize_relative(event.get('path','')),event.get('operation','').upper(),event.get('action_id')))
                    if event.get('action_id') not in performed_ids: errors.append(f"filesystem write audit event {event.get('event_id')} references an action_id not present in Execution Record")
                if Counter(actual_events)!=Counter(expected_events):
                    errors.append(f'filesystem write audit events differ from change_set: audit={sorted(actual_events)}, record={sorted(expected_events)}')
        except Exception as exc: errors.append(f'workspace attestation/Git inventory: {exc}')
    # 7. Retry and chronology invariants.
    if record.get('execution_status')=='SUCCEEDED':
        try:
            start=parse_time(record.get('started_at')); end=parse_time(record.get('ended_at'))
            if end<start: errors.append('ended_at precedes started_at')
        except Exception as exc: errors.append(f'SUCCEEDED record requires timezone-aware timestamps: {exc}')
        if not record.get('actions_performed'): errors.append('SUCCEEDED record requires at least one action')
        if any(not x.get('authorized',False) for x in record.get('deviations',[])): errors.append('SUCCEEDED record contains unauthorized deviations')
        if record.get('failure_details',{}).get('recovery_required'): errors.append('SUCCEEDED record retains unresolved recovery_required')
    if record.get('attempt_number',1)>1:
        idem=record.get('idempotency',{})
        if idem.get('guarantee') in (None,'UNKNOWN') or idem.get('state_checked') is not True: errors.append('retry requires known idempotency guarantee and state_checked=true')
    if errors:
        print(f'FAIL: {len(errors)} Execution Record v1.2.0 issue(s)')
        for e in errors: print('ERROR:',e)
        return 1
    print(f'PASS: Execution Record {record.get("execution_record_id")} is bound to exact contracts, stable action IDs, signed approvals, output scope, Git inventory and trusted workspace attestation.')
    return 0
if __name__=='__main__': raise SystemExit(main())
