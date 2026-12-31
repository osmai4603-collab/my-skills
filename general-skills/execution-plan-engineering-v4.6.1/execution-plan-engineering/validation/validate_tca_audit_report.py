#!/usr/bin/env python3
"""Validate an external auditor's TCA plan-audit report against a frozen manifest."""
from __future__ import annotations
import argparse, hashlib, json, sys
from pathlib import Path
try: from jsonschema import Draft202012Validator, FormatChecker
except ImportError: print('ERROR: install jsonschema>=4.18,<5',file=sys.stderr); raise SystemExit(2)
HERE=Path(__file__).resolve().parent; SCHEMA=HERE.parent/'contracts'/'schemas'/'tca-plan-audit-report.schema.json'
REQUIRED_CHECKS={f'TCA-AUD-{i:03d}' for i in range(1,13)}
def read(p): return json.loads(Path(p).read_text(encoding='utf-8'))
def main():
 ap=argparse.ArgumentParser(description=__doc__); ap.add_argument('manifest',type=Path); ap.add_argument('report',type=Path); a=ap.parse_args()
 try: plan=read(a.manifest); report=read(a.report); schema=read(SCHEMA)
 except Exception as e: print(f'FAIL: cannot load manifest/report/schema: {e}'); return 2
 errors=[f'{list(e.absolute_path)} {e.message}' for e in Draft202012Validator(schema,format_checker=FormatChecker()).iter_errors(report)]
 snapshot=report.get('plan_snapshot',{}); manifest=a.manifest.resolve(); digest=hashlib.sha256(manifest.read_bytes()).hexdigest()
 if snapshot.get('plan_id')!=plan.get('plan_id') or snapshot.get('plan_version')!=plan.get('plan_version'): errors.append('audit report plan identity/version does not match manifest')
 if snapshot.get('manifest_sha256','').lower()!=digest.lower(): errors.append('audit report manifest SHA-256 does not match the audited plan snapshot')
 checks=report.get('checks',[]); ids=[x.get('check_id') for x in checks]
 if len(ids)!=len(set(ids)): errors.append('duplicate TCA audit check_id')
 if set(ids)!=REQUIRED_CHECKS: errors.append(f'TCA audit check coverage mismatch; missing={sorted(REQUIRED_CHECKS-set(ids))}, unknown={sorted(set(ids)-REQUIRED_CHECKS)}')
 evidence_by_id={x.get('evidence_id'):x for x in plan.get('evidence_registry',[])}
 def check_evidence(evidence_id, usage):
  item=evidence_by_id.get(evidence_id)
  if not item:
   errors.append(f'{usage} references unregistered evidence {evidence_id}'); return
  if item.get('status')!='CURRENT' or item.get('result')!='PASS':
   errors.append(f'{usage} evidence {evidence_id} must be CURRENT/PASS')
  locator=item.get('locator',''); rel=Path(locator)
  if rel.is_absolute() or '..' in rel.parts or '\\' in locator:
   errors.append(f'{usage} evidence {evidence_id} has unsafe locator {locator}'); return
  artifact=(manifest.parent/rel).resolve()
  if manifest.parent.resolve() not in artifact.parents or not artifact.is_file():
   errors.append(f'{usage} evidence {evidence_id} file is missing or outside plan root'); return
  digest=item.get('sha256')
  if not digest:
   errors.append(f'{usage} evidence {evidence_id} requires sha256'); return
  if hashlib.sha256(artifact.read_bytes()).hexdigest().lower()!=str(digest).lower():
   errors.append(f'{usage} evidence {evidence_id} SHA-256 mismatch')
 for check in checks:
  if check.get('status')=='PASS' and not check.get('evidence_refs'): errors.append(f"{check.get('check_id')} PASS requires evidence_refs")
  for evidence_id in check.get('evidence_refs',[]): check_evidence(evidence_id,check.get('check_id'))
 for finding in report.get('findings',[]):
  for evidence_id in finding.get('evidence_refs',[]): check_evidence(evidence_id,finding.get('finding_id','finding'))
 expected=set()
 for group,kind,id_field in [('work_packages','WORK_PACKAGE','work_package_id'),('execution_contracts','EXECUTION','execution_contract_id'),('verification_contracts','VERIFICATION','verification_contract_id')]:
  for item in plan.get(group,[]):
   ref=item['contract_ref']; expected.add((kind,item[id_field],ref['revision'],ref['schema_version']))
 actual={(x.get('contract_type'),x.get('id'),x.get('contract_revision'),x.get('schema_version')) for x in report.get('contract_coverage',[])}
 if actual!=expected: errors.append(f'contract coverage mismatch; missing={sorted(expected-actual)}, extra={sorted(actual-expected)}')
 for item in report.get('contract_coverage',[]):
  if item.get('review_status')!='PASS' and report.get('decision')=='ACCEPTED': errors.append('ACCEPTED audit cannot contain non-PASS contract reviews')
 counts={s:sum(x.get('severity')==s for x in report.get('findings',[])) for s in ('CRITICAL','HIGH','MEDIUM','LOW','INFO')}
 for k,v in counts.items():
  if report.get('summary',{}).get(k.lower())!=v: errors.append(f'audit summary {k.lower()} count does not match finding list')
 if report.get('decision')=='ACCEPTED':
  if report.get('audit_status')!='COMPLETED': errors.append('ACCEPTED audit requires audit_status COMPLETED')
  if any(x.get('status')!='PASS' for x in checks): errors.append('ACCEPTED audit requires all 12 checks PASS')
  if counts['CRITICAL'] or counts['HIGH']: errors.append('ACCEPTED audit cannot contain CRITICAL/HIGH findings')
 if errors: print(f'FAIL: {len(errors)} audit report issue(s)'); [print('ERROR:',e) for e in errors]; return 1
 print(f"PASS: audit {report['audit_id']} covers all {len(expected)} active contracts and all 12 TCA checks; decision={report['decision']}.")
 return 0
if __name__=='__main__': raise SystemExit(main())
