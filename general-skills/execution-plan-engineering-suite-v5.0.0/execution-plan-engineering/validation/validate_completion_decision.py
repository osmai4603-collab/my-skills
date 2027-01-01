#!/usr/bin/env python3
"""Validate standalone Completion Decision against an exact Verification Record file and WorkPackage."""
from __future__ import annotations
import argparse, hashlib, json, sys
from pathlib import Path
try:
    from jsonschema import Draft202012Validator, FormatChecker
except ImportError:
    Draft202012Validator=None; FormatChecker=None
ROOT=Path(__file__).resolve().parents[2]
CD_SCHEMA=ROOT/'execution-plan-engineering/templates/contracts/completion-decision.schema.json'
VR_SCHEMA=ROOT/'execution-plan-engineering/templates/contracts/verification-record.schema.json'
def sha256(p:Path)->str:
    h=hashlib.sha256()
    with p.open('rb') as f:
        for chunk in iter(lambda:f.read(1024*1024),b''): h.update(chunk)
    return h.hexdigest()
def validate(decision:dict, evidence_root:Path, work_package:dict|None=None, evidence_artifacts_root:Path|None=None)->list[str]:
    errors=[]
    if Draft202012Validator is None: return ['jsonschema>=4.18,<5 is required']
    for label,schema_path,doc in [('Completion Decision',CD_SCHEMA,decision)]:
        schema=json.loads(schema_path.read_text(encoding='utf-8'))
        errors += [f'{label} schema error at {".".join(map(str,e.absolute_path)) or "$"}: {e.message}' for e in Draft202012Validator(schema,format_checker=FormatChecker()).iter_errors(doc)]
    if errors: return errors
    ref=decision['verification_record_ref']; raw=Path(ref['path'])
    if raw.is_absolute() or '..' in raw.parts:
        return ['verification_record_ref.path must be a safe relative path']
    root=evidence_root.resolve(); candidate=root/raw
    # Reject symlinks in every path component before resolving the target.
    current=root
    for part in raw.parts:
        current=current/part
        if current.is_symlink(): return ['verification record path must not traverse symlinks']
    target=candidate.resolve()
    try: target.relative_to(root)
    except ValueError: return ['verification record escapes evidence_root']
    if not target.is_file(): return ['verification record must resolve to a regular file under evidence_root']
    actual_hash=sha256(target)
    if actual_hash.lower()!=ref['sha256'].lower(): errors.append('verification_record_ref.sha256 does not match file bytes')
    vr=json.loads(target.read_text(encoding='utf-8'))
    schema=json.loads(VR_SCHEMA.read_text(encoding='utf-8'))
    errors += [f'Verification Record schema error at {".".join(map(str,e.absolute_path)) or "$"}: {e.message}' for e in Draft202012Validator(schema,format_checker=FormatChecker()).iter_errors(vr)]
    for field in ('plan_id','plan_version','work_package_id','work_package_revision'):
        if decision.get(field)!=vr.get(field): errors.append(f'Completion Decision {field} does not match referenced Verification Record')
    if decision['verification_record_ref']['record_id']!=vr.get('record_id'): errors.append('verification_record_ref.record_id does not match Verification Record')
    if decision.get('decision')=='ACCEPTED':
        if vr.get('overall_verdict')!='PASS': errors.append('ACCEPTED requires Verification Record overall_verdict=PASS')
        criterion_results=vr.get('criterion_results',[])
        criterion_ids=[x.get('criterion_id') for x in criterion_results if isinstance(x,dict)]
        if len(criterion_ids)!=len(set(criterion_ids)):
            errors.append('ACCEPTED cannot reference duplicate criterion results')
        for result in criterion_results:
            if not isinstance(result,dict):
                errors.append('ACCEPTED requires a valid result for every criterion'); continue
            if result.get('verdict')!='PASS' or not result.get('evidence_refs'):
                errors.append(f"ACCEPTED requires criterion {result.get('criterion_id')} PASS with at least one evidence reference")
            suff=result.get('evidence_sufficiency')
            if not isinstance(suff,dict):
                errors.append(f"ACCEPTED requires evidence_sufficiency for criterion {result.get('criterion_id')}")
            else:
                compatible={
                    'AUTOMATED_TEST': {'AUTOMATED_TEST_REPORT'},
                    'STATIC_INSPECTION': {'STATIC_ANALYSIS_REPORT'},
                    'CONTRACT_CHECK': {'CONTRACT_TEST_REPORT'},
                    'BENCHMARK': {'BENCHMARK_REPORT'},
                    'MANUAL_REVIEW': {'MANUAL_REVIEW_NOTE'},
                }
                required=suff.get('required_testability')
                evidence_type=suff.get('evidence_type')
                if evidence_type not in compatible.get(required,set()):
                    errors.append(f"evidence_type {evidence_type!r} is insufficient for required_testability {required!r}")
                if suff.get('uncovered_gaps'):
                    errors.append(f"ACCEPTED cannot contain uncovered evidence gaps for criterion {result.get('criterion_id')}")
                if (suff.get('failed_assertions') or 0)>0 or (suff.get('skipped_assertions') or 0)>0:
                    errors.append(f"ACCEPTED cannot contain failed or skipped assertions for criterion {result.get('criterion_id')}")
            if evidence_artifacts_root is None:
                errors.append('ACCEPTED requires --evidence-artifacts-root to resolve every evidence reference')
            else:
                root_evidence=evidence_artifacts_root.resolve()
                for evidence_ref in result.get('evidence_refs',[]):
                    evidence_path=Path(evidence_ref)
                    if evidence_path.is_absolute() or '..' in evidence_path.parts:
                        errors.append(f"evidence reference must be a safe relative path: {evidence_ref}"); continue
                    current=root_evidence
                    symlink=False
                    for part in evidence_path.parts:
                        current=current/part
                        if current.is_symlink(): symlink=True; break
                    if symlink:
                        errors.append(f"evidence reference must not traverse symlinks: {evidence_ref}"); continue
                    target=(root_evidence/evidence_path).resolve()
                    try: target.relative_to(root_evidence)
                    except ValueError:
                        errors.append(f"evidence reference escapes evidence_artifacts_root: {evidence_ref}"); continue
                    if not target.is_file() or target.stat().st_size==0:
                        errors.append(f"evidence reference does not resolve to a non-empty file: {evidence_ref}")
        if (decision.get('decided_by') or '').strip().casefold() in {(vr.get('executor') or '').strip().casefold(),(vr.get('verifier') or '').strip().casefold()}:
            errors.append('Acceptance Owner must be distinct from executor and verifier')
    if work_package:
        for field in ('work_package_id','contract_revision'):
            want=work_package.get(field)
            got=decision.get('work_package_id') if field=='work_package_id' else decision.get('work_package_revision')
            if want!=got: errors.append(f'Completion Decision {field} does not match approved WorkPackage')
        if decision.get('plan_id')!=work_package.get('plan_id') or decision.get('plan_version')!=work_package.get('plan_version'):
            errors.append('Completion Decision plan identity does not match approved WorkPackage')
    return errors
def main()->int:
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('decision',type=Path); p.add_argument('--evidence-root',type=Path,required=True,help='root containing the exact Verification Record file'); p.add_argument('--evidence-artifacts-root',type=Path,help='root used to resolve all Verification Record evidence_refs'); p.add_argument('--work-package',type=Path)
    a=p.parse_args(); d=json.loads(a.decision.read_text(encoding='utf-8')); wp=json.loads(a.work_package.read_text(encoding='utf-8')) if a.work_package else None
    errors=validate(d,a.evidence_root,wp,a.evidence_artifacts_root)
    for e in errors: print('ERROR:',e)
    if not errors: print('PASS: standalone Completion Decision matches the exact Verification Record bytes and identity')
    return 1 if errors else 0
if __name__=='__main__': raise SystemExit(main())
