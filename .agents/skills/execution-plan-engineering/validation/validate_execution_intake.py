#!/usr/bin/env python3
"""Validate native TCA intake for execution-safety without broadening authority."""
from __future__ import annotations
import argparse, hashlib, json, sys
from pathlib import Path
try:
 from jsonschema import Draft202012Validator, FormatChecker
except ImportError: print('ERROR: install requirements.txt',file=sys.stderr); raise SystemExit(2)
ROOT=Path(__file__).resolve().parents[1]; SCHEMA=ROOT/'contracts'/'schemas'

def read(p): return json.loads(Path(p).read_text(encoding='utf-8'))

def safe_bundle_file(root: Path, relative: str) -> Path:
 if not isinstance(relative, str) or not relative: raise ValueError('contract path must be a non-empty relative string')
 rel=Path(relative)
 if rel.is_absolute() or '..' in rel.parts or '\\' in relative or (len(relative)>=2 and relative[1]==':'):
  raise ValueError(f'unsafe contract path: {relative!r}')
 current=root.resolve()
 for part in rel.parts:
  current=current/part
  if current.is_symlink(): raise ValueError(f'contract path contains a symlink: {relative!r}')
 full=(root/rel).resolve()
 if root.resolve() not in full.parents or not full.is_file():
  raise ValueError(f'contract path is missing or escapes the plan bundle: {relative!r}')
 return full

def exact_ref(entry: dict, contract: dict, label: str, identity_field: str) -> None:
 ref=entry.get('contract_ref', {})
 expected=(contract.get(identity_field), contract.get('contract_revision'), contract.get('schema_version'))
 actual=(ref.get('id'), ref.get('revision'), ref.get('schema_version'))
 if actual != expected:
  raise ValueError(f'{label} manifest contract_ref does not match the exact contract identity/revision/schema: expected={expected}, actual={actual}')
def scope_patterns(contract):
 scope=contract.get('write_scope',{})
 patterns=list(scope.get('allow',[]))+list(scope.get('deny',[]))
 for item in contract.get('protected_resources',[]): patterns.extend(item.get('path_patterns',[]))
 return patterns

def main():
 ap=argparse.ArgumentParser(description=__doc__); ap.add_argument('manifest',type=Path); ap.add_argument('--work-package',required=True); ap.add_argument('--execution-contract',required=True); ap.add_argument('--output',type=Path)
 a=ap.parse_args(); root=a.manifest.resolve().parent; plan=read(a.manifest); errors=[]
 wp_entry=next((x for x in plan.get('work_packages',[]) if x.get('work_package_id')==a.work_package),None)
 ec_entry=next((x for x in plan.get('execution_contracts',[]) if x.get('execution_contract_id')==a.execution_contract),None)
 if not wp_entry or not ec_entry: print('BLOCKED: selected WorkPackage or Execution Contract is not active in manifest'); return 1
 try:
  wp_path=safe_bundle_file(root,wp_entry.get('contract_ref',{}).get('path',''))
  ec_path=safe_bundle_file(root,ec_entry.get('contract_ref',{}).get('path',''))
  wp=read(wp_path); ec=read(ec_path)
  exact_ref(wp_entry,wp,'WorkPackage','work_package_id')
  exact_ref(ec_entry,ec,'Execution Contract','execution_contract_id')
 except Exception as exc:
  print(f'BLOCKED: unsafe or inconsistent source contract reference: {exc}')
  return 1
 if ec_entry.get('work_package_id') != wp.get('work_package_id'):
  print('BLOCKED: manifest Execution Contract is assigned to a different WorkPackage'); return 1
 for key,doc in [('work-package.schema.json',wp)]:
  schema=read(SCHEMA/key)
  errors += [f'{key}: {list(e.absolute_path)} {e.message}' for e in Draft202012Validator(schema,format_checker=FormatChecker()).iter_errors(doc)]
 ec_schema = read(SCHEMA/'execution-contract.schema.json') if ec.get('schema_version') == '1.1.0' else read(SCHEMA/'legacy'/'execution-contract-1.0.0.schema.json')
 errors += [f'execution-contract.schema.json: {list(e.absolute_path)} {e.message}' for e in Draft202012Validator(ec_schema,format_checker=FormatChecker()).iter_errors(ec)]
 if wp.get('contract_status')!='APPROVED' or ec.get('contract_status')!='APPROVED': errors.append('Execution intake requires APPROVED WorkPackage and Execution Contract')
 ref=ec.get('work_package_ref',{})
 if ref!={'contract_type':'WORK_PACKAGE','id':wp.get('work_package_id'),'contract_revision':wp.get('contract_revision'),'schema_version':wp.get('schema_version')}: errors.append('Execution Contract does not pin the exact active WorkPackage revision/schema')
 if ec.get('schema_version') == '1.1.0':
  action_ids=[x.get('action_id') for x in ec.get('allowed_actions',[])]
  prohibited_ids=[x.get('action_id') for x in ec.get('prohibited_actions',[])]
  if len(action_ids)!=len(set(action_ids)): errors.append('allowed_actions action_id values must be unique')
  if len(prohibited_ids)!=len(set(prohibited_ids)): errors.append('prohibited_actions action_id values must be unique')
  if set(action_ids)&set(prohibited_ids): errors.append('an action_id cannot be both allowed and prohibited')
  from path_policy import validate_pattern
  for pattern in scope_patterns(ec):
   try: validate_pattern(pattern)
   except ValueError as exc: errors.append(f'invalid path pattern {pattern!r}: {exc}')
  gates=ec.get('approval_gates',[])
  gate_actions=[x.get('action_id') for x in gates]
  if len(gate_actions)!=len(set(gate_actions)): errors.append('approval_gates must not duplicate action_id')
  by_id={x.get('action_id'):x for x in ec.get('allowed_actions',[])}
  for gate in gates:
   action=by_id.get(gate.get('action_id'))
   if not action: errors.append(f"approval gate {gate.get('gate_id')} references unknown action_id {gate.get('action_id')}")
   elif action.get('approval_required') is not True: errors.append(f"approval gate {gate.get('gate_id')} references action not marked approval_required")
  for action in ec.get('allowed_actions',[]):
   if action.get('approval_required') and action.get('action_id') not in gate_actions: errors.append(f"approval-required action {action.get('action_id')} has no approval gate")
 else:
  overlap=set(ec.get('allowed_actions',[])) & set(ec.get('prohibited_actions',[]))
  if overlap: errors.append(f'allowed/prohibited action overlap: {sorted(overlap)}')
 scope=ec.get('write_scope',{})
 if ec.get('schema_version') == '1.1.0':
  if scope.get('mode')=='ALLOW_LIST' and not scope.get('allow'): errors.append('ALLOW_LIST requires at least one allow pattern')
  if scope.get('mode')=='DENY_LIST' and not scope.get('deny'): errors.append('DENY_LIST requires at least one deny pattern')
  if scope.get('mode')=='EXPLICIT_APPROVAL' and not ec.get('approval_gates'): errors.append('EXPLICIT_APPROVAL requires at least one explicit approval gate')
  if not scope.get('permitted_operations'): errors.append('write_scope requires at least one permitted operation')
  protected_ids=[x.get('resource_id') for x in ec.get('protected_resources',[])]
  if len(protected_ids)!=len(set(protected_ids)): errors.append('protected_resources resource_id values must be unique')
 else:
  if scope.get('mode')=='ALLOW_LIST' and (not scope.get('allow') or not scope.get('deny')): errors.append('legacy ALLOW_LIST requires non-empty allow and deny constraints')
 for pre in ec.get('preconditions',[]):
  if isinstance(pre,dict) and pre.get('status') in ('UNMET','BLOCKED'): errors.append(f"unmet precondition: {pre.get('description',pre)}")
 if errors:
  print('BLOCKED: native TCA execution intake failed closed'); [print('ERROR:',e) for e in errors]; return 1
 intake_version = '1.2.0' if ec.get('schema_version') == '1.1.0' else '1.1.0'
 intake={'schema_version':intake_version,'intake_status':'READY_FOR_EXECUTION_SAFETY_PREFLIGHT','tca_specification':'TCA-SPEC-001@1.0.0','work_package_ref':{'id':wp['work_package_id'],'contract_revision':wp['contract_revision'],'schema_version':wp['schema_version']},'execution_contract_ref':{'id':ec['execution_contract_id'],'contract_revision':ec['contract_revision'],'schema_version':ec['schema_version']},'source_artifacts':{'work_package':{'path':wp_entry['contract_ref']['path'],'sha256':hashlib.sha256(wp_path.read_bytes()).hexdigest()},'execution_contract':{'path':ec_entry['contract_ref']['path'],'sha256':hashlib.sha256(ec_path.read_bytes()).hexdigest()}},'objective':wp['objective'],'expected_outcome':wp['expected_outcome'],'scope':wp['scope'],'required_inputs':wp['required_inputs'],'expected_outputs':wp['expected_outputs'],'execution_role':ec['execution_role'],'required_capabilities':ec['required_capabilities'],'executor_constraints':ec.get('executor_constraints',{}),'preconditions':ec['preconditions'],'dependency_readiness':ec['dependency_readiness'],'environment_requirements':ec.get('environment_requirements',[]),'tool_requirements':ec.get('tool_requirements',[]),'execution_strategy':ec['execution_strategy'],'execution_steps':ec['execution_steps'],'allowed_actions':ec['allowed_actions'],'prohibited_actions':ec['prohibited_actions'],'write_scope':ec['write_scope'],'protected_resources':ec['protected_resources'],'change_constraints':ec['change_constraints'],'concurrency_policy':ec['concurrency_policy'],'failure_policy':ec['failure_policy'],'resource_constraints':ec.get('resource_constraints',[]),'retry_policy':ec['retry_policy'],'rollback_policy':ec.get('rollback_policy'),'checkpoint_policy':ec.get('checkpoint_policy'),'approval_gates':ec.get('approval_gates',[]),'handoff_requirements':ec['handoff_requirements'],'deviation_policy':ec['deviation_policy'],'authority_expansion_permitted':False,'execution_authorized':False,'next_action':'execution-safety must perform repository/environment preflight and obtain its own execution gate before making changes'}
 if intake_version == '1.2.0':
  intake['write_scope']['path_match_policy']='SEGMENT_AWARE_GLOB_V1'
  intake['write_scope']['symlink_policy']='DENY'
 raw=json.dumps(intake,ensure_ascii=False,indent=2)
 if a.output:a.output.write_text(raw+'\n',encoding='utf-8')
 print(raw); return 0
if __name__=='__main__': raise SystemExit(main())
