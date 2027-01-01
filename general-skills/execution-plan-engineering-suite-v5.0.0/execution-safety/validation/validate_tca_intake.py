#!/usr/bin/env python3
"""Validate TCA intake shape, source hashes and exact source-contract projection."""
import argparse, hashlib, json, sys
from pathlib import Path
try: from jsonschema import Draft202012Validator
except ImportError: print('ERROR: install jsonschema>=4.18,<5',file=sys.stderr); raise SystemExit(2)
CONTRACTS=Path(__file__).resolve().parents[1]/'contracts'
SCHEMAS={'1.0.0': CONTRACTS/'tca-execution-intake-v1.0.schema.json', '1.1.0': CONTRACTS/'tca-execution-intake-v1.1.schema.json', '1.2.0': CONTRACTS/'tca-execution-intake.schema.json'}

def read(path): return json.loads(Path(path).read_text(encoding='utf-8'))
def safe_source(root, rel):
 p=Path(rel)
 if p.is_absolute() or '..' in p.parts or '\\' in rel: raise ValueError(f'unsafe source path: {rel}')
 current=root
 for part in p.parts:
  current=current/part
  if current.is_symlink(): raise ValueError(f'symlink source path is forbidden: {rel}')
 full=(root/p).resolve()
 if root not in full.parents or not full.is_file(): raise ValueError(f'missing or out-of-root source artifact: {rel}')
 return full

def main():
 ap=argparse.ArgumentParser(description=__doc__); ap.add_argument('intake',type=Path); ap.add_argument('--bundle-root',required=True,type=Path); a=ap.parse_args()
 try:
  doc=read(a.intake)
  root=a.bundle_root.resolve()
  version=doc.get('schema_version')
  if version not in SCHEMAS: raise ValueError(f'unsupported TCA Execution Intake schema_version: {version!r}')
  schema=read(SCHEMAS[version])
 except Exception as e: print(f'BLOCKED: cannot load intake/schema/bundle root: {e}'); return 2
 errors=[f'{list(e.absolute_path)} {e.message}' for e in Draft202012Validator(schema).iter_errors(doc)]
 if errors: print('BLOCKED: TCA intake rejected'); [print('ERROR:',e) for e in errors]; return 1
 if doc.get('execution_authorized') is not False or doc.get('authority_expansion_permitted') is not False:
  errors.append('intake must not authorize execution or permission expansion')
 try:
  refs=doc['source_artifacts']
  wp_path=safe_source(root,refs['work_package']['path']); ec_path=safe_source(root,refs['execution_contract']['path'])
  for kind,path,ref in [('work_package',wp_path,refs['work_package']),('execution_contract',ec_path,refs['execution_contract'])]:
   actual=hashlib.sha256(path.read_bytes()).hexdigest()
   if actual.lower()!=ref['sha256'].lower(): errors.append(f'{kind} source hash mismatch')
  wp=read(wp_path); ec=read(ec_path)
  if wp.get('contract_status')!='APPROVED' or ec.get('contract_status')!='APPROVED': errors.append('source contracts must remain APPROVED')
  if doc['work_package_ref']!={'id':wp.get('work_package_id'),'contract_revision':wp.get('contract_revision'),'schema_version':wp.get('schema_version')}: errors.append('WorkPackage reference does not match source contract')
  if doc['execution_contract_ref']!={'id':ec.get('execution_contract_id'),'contract_revision':ec.get('contract_revision'),'schema_version':ec.get('schema_version')}: errors.append('Execution Contract reference does not match source contract')
  wp_fields=('objective','expected_outcome','scope','required_inputs','expected_outputs')
  ec_fields=['execution_role','required_capabilities','preconditions','execution_steps','allowed_actions','prohibited_actions','write_scope','protected_resources','change_constraints','concurrency_policy','failure_policy','retry_policy','rollback_policy','checkpoint_policy','handoff_requirements','deviation_policy']
  if doc.get('schema_version') in ('1.1.0','1.2.0'):
   ec_fields += ['executor_constraints','dependency_readiness','environment_requirements','tool_requirements','execution_strategy','resource_constraints','approval_gates']
  for field in wp_fields:
   if doc.get(field)!=wp.get(field): errors.append(f'intake field {field} differs from the source WorkPackage')
  optional_defaults={'executor_constraints':{},'environment_requirements':[],'tool_requirements':[], 'resource_constraints':[], 'approval_gates':[]}
  for field in ec_fields:
   source_value=ec.get(field,optional_defaults.get(field))
   if doc.get(field)!=source_value: errors.append(f'intake field {field} differs from the source Execution Contract')
 except Exception as e: errors.append(f'source integrity validation failed: {e}')
 if doc.get('schema_version') != '1.2.0' and set(doc.get('allowed_actions',[])) & set(doc.get('prohibited_actions',[])): errors.append('action is both allowed and prohibited')
 if doc.get('schema_version') == '1.2.0':
  from path_policy import validate_pattern
  for pattern in list(doc.get('write_scope',{}).get('allow',[]))+list(doc.get('write_scope',{}).get('deny',[])):
   try: validate_pattern(pattern)
   except ValueError as exc: errors.append(f'invalid path pattern {pattern!r}: {exc}')
  resource_ids=[x.get('resource_id') for x in doc.get('protected_resources',[])]
  if len(resource_ids)!=len(set(resource_ids)): errors.append('protected_resources resource_id values must be unique')
  for resource in doc.get('protected_resources',[]):
   if not resource.get('protected_operations'): errors.append(f"protected resource {resource.get('resource_id')} must declare protected_operations")
   for pattern in resource.get('path_patterns',[]):
    try: validate_pattern(pattern)
    except ValueError as exc: errors.append(f"invalid protected-resource path pattern {pattern!r}: {exc}")
  ids=[x.get('action_id') for x in doc.get('allowed_actions',[])]
  prohibited_ids=[x.get('action_id') for x in doc.get('prohibited_actions',[])]
  if len(ids)!=len(set(ids)): errors.append('allowed_actions action_id values must be unique')
  if len(prohibited_ids)!=len(set(prohibited_ids)): errors.append('prohibited_actions action_id values must be unique')
  if set(ids)&set(prohibited_ids): errors.append('an action_id cannot be both allowed and prohibited')
  by_id={x.get('action_id'):x for x in doc.get('allowed_actions',[])}
  gate_ids=[x.get('action_id') for x in doc.get('approval_gates',[])]
  if len(gate_ids)!=len(set(gate_ids)): errors.append('approval_gates action_id values must be unique')
  for gate in doc.get('approval_gates',[]):
   action=by_id.get(gate.get('action_id'))
   if action is None or action.get('approval_required') is not True: errors.append(f"approval gate {gate.get('gate_id')} must bind an approval-required action_id")
  for action in doc.get('allowed_actions',[]):
   if action.get('approval_required') and action.get('action_id') not in gate_ids: errors.append(f"approval-required action {action.get('action_id')} has no gate")
 scope=doc.get('write_scope',{})
 if scope.get('mode')=='ALLOW_LIST' and not scope.get('allow'): errors.append('ALLOW_LIST is empty')
 if scope.get('mode')=='DENY_LIST' and not scope.get('deny'): errors.append('DENY_LIST requires a deny pattern')
 if scope.get('mode')=='EXPLICIT_APPROVAL' and not doc.get('approval_gates'): errors.append('EXPLICIT_APPROVAL requires an explicit approval gate')
 if not scope.get('permitted_operations'): errors.append('write_scope requires permitted_operations')
 if errors: print('BLOCKED: TCA intake rejected'); [print('ERROR:',e) for e in errors]; return 1
 print('PASS: TCA intake matches its exact, hashed source contracts and preserves the authority boundary.')
 print('NEXT: execution-safety must still perform Git/environment preflight, dependency readiness, file ownership, risk gates and approvals. This result does not authorize changes.')
 return 0
if __name__=='__main__': raise SystemExit(main())
