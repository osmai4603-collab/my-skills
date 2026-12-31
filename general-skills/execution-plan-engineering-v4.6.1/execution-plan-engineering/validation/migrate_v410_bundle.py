#!/usr/bin/env python3
"""Create a separate v4.2.0 migration copy while retaining all superseded contract revisions."""
from __future__ import annotations
import argparse, hashlib, json, shutil, sys
from datetime import datetime, timezone
from pathlib import Path

def main():
 ap=argparse.ArgumentParser(description=__doc__); ap.add_argument('source_manifest',type=Path); ap.add_argument('output_dir',type=Path)
 a=ap.parse_args(); source=a.source_manifest.resolve(); src_root=source.parent; out=a.output_dir.resolve()
 if out.exists(): print(f'ERROR: output already exists: {out}'); return 2
 try: shutil.copytree(src_root,out)
 except Exception as e: print(f'ERROR: cannot create migration copy: {e}'); return 2
 manifest=out/source.name; plan=json.loads(manifest.read_text(encoding='utf-8')); now=datetime.now(timezone.utc).isoformat(); history=[]; migration_items=[]
 id_fields={'WORK_PACKAGE':'work_package_id','EXECUTION':'execution_contract_id','VERIFICATION':'verification_contract_id'}
 groups={'WORK_PACKAGE':'work_packages','EXECUTION':'execution_contracts','VERIFICATION':'verification_contracts'}
 for kind,group in groups.items():
  for entry in plan.get(group,[]):
   contract_path=out/entry['contract_ref']['path']; old=json.loads(contract_path.read_text(encoding='utf-8')); old_id=old[id_fields[kind]]; old_rev=old['contract_revision']
   archive_dir=out/'contracts'/'history'; archive_dir.mkdir(parents=True,exist_ok=True)
   archive=archive_dir/f'{old_id}-r{old_rev}.json'
   if archive.exists(): print(f'ERROR: archive conflict {archive}'); return 2
   shutil.copy2(contract_path,archive); digest=hashlib.sha256(archive.read_bytes()).hexdigest()
   history.append({'contract_type':kind,'contract_id':old_id,'contract_revision':old_rev,'schema_version':old['schema_version'],'path':archive.relative_to(out).as_posix(),'record_status':'SUPERSEDED','archived_at':now,'superseded_by_revision':old_rev+1,'change_id':'CR-MIGRATE-V410-TO-V420','content_sha256':digest})
   new=old.copy(); new['contract_revision']=old_rev+1; new['updated_at']=now; new['contract_status']='DRAFT'
   if kind=='WORK_PACKAGE':
    new['schema_version']='1.2.0'
    for criterion in new.get('acceptance_criteria',[]):
     criterion['testability']={'classification':'REVIEWABLE','observable_condition':'MIGRATION_REQUIRES_HUMAN_REFINEMENT: define the observable artifact/state and its inspection boundary.','pass_condition':'MIGRATION_REQUIRES_HUMAN_REFINEMENT: define an objective, unambiguous pass condition before approval.','verification_method':'REVIEW'}
    new['duration_estimate']={'status':'NOT_ESTIMATED','rationale':'Migration does not infer schedule duration; estimate from project evidence before baselining.'}
    new['resource_estimates']=[]
    new['resource_assessment']={'status':'NOT_ASSESSED','rationale':'Migration does not invent staffing/capacity assumptions; assess project roles and available capacity before baselining.','assessed_by':'migration-utility','assessed_at':now}
   entry['contract_ref']={'id':old_id,'revision':new['contract_revision'],'schema_version':new['schema_version'],'path':contract_path.relative_to(out).as_posix()}
   migration_items.append({'contract_type':kind,'contract_id':old_id,'old_revision':old_rev,'new_revision':new['contract_revision'],'reapproval_required':True})
   contract_path.write_text(json.dumps(new,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
   if kind in ('EXECUTION','VERIFICATION'):
    wp_entry=next((w for w in plan['work_packages'] if w['work_package_id']==entry['work_package_id']),None)
    if wp_entry:
     wpnew=json.loads((out/wp_entry['contract_ref']['path']).read_text(encoding='utf-8'))
     new['work_package_ref']={'contract_type':'WORK_PACKAGE','id':wpnew['work_package_id'],'contract_revision':wpnew['contract_revision'],'schema_version':wpnew['schema_version']}
     contract_path.write_text(json.dumps(new,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 # update active manifest revision pins to the new WorkPackage refs
 for e in plan.get('execution_contracts',[])+plan.get('verification_contracts',[]):
  wp=next((w for w in plan['work_packages'] if w['work_package_id']==e['work_package_id']),None)
  if wp:
   c=json.loads((out/e['contract_ref']['path']).read_text(encoding='utf-8'))
   c['work_package_ref']={'contract_type':'WORK_PACKAGE','id':wp['work_package_id'],'contract_revision':wp['contract_ref']['revision'],'schema_version':wp['contract_ref']['schema_version']}
   (out/e['contract_ref']['path']).write_text(json.dumps(c,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 plan['schema_version']='2.2.0'; plan.setdefault('contract_history',[]).extend(history); plan['updated_at']=now; plan['status']='REPLANNING'
 # Content hashes are filled only when an existing evidence artifact is available; missing evidence is superseded.
 for ev in plan.get('evidence_registry',[]):
  if ev.get('status')!='CURRENT' or ev.get('evidence_type') not in ('FILE','COMMAND_OUTPUT','TEST_REPORT'): continue
  p=Path(ev.get('locator','')); full=(out/p).resolve()
  if p.is_absolute() or '..' in p.parts or (out not in full.parents and full!=out) or not full.is_file():
   ev['status']='SUPERSEDED'; ev.setdefault('limitations',[]).append('Superseded during migration: artifact could not be safely resolved and hashed.')
  else: ev['sha256']=hashlib.sha256(full.read_bytes()).hexdigest()
 for i,item in enumerate(plan.get('change_log',[])):
  if not isinstance(item,dict) or not item.get('change_id'):
   print('ERROR: untyped legacy change_log item requires manual migration; source copy is preserved.'); return 2
 plan.setdefault('decisions',[]); plan.setdefault('assumptions',[]); plan.setdefault('open_questions',[]); plan.setdefault('change_log',[])
 plan['change_log'].append({'change_id':'CR-MIGRATE-V410-TO-V420','change_type':'OTHER','summary':'Migrate contracts and manifest to the v4.2.0 schema while preserving previous revisions.','requested_by':'Migration Utility','requested_at':now,'status':'ANALYZED','target_ids':[x['contract_id'] for x in migration_items]})
 manifest.write_text(json.dumps(plan,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 report={'migration':'v4.1.0-to-v4.2.0','source_manifest':str(source),'output_manifest':str(manifest),'created_at':now,'status':'MIGRATED_REQUIRES_REFINEMENT_AND_REAPPROVAL','contracts':migration_items,'archived_contract_revisions':len(history),'required_follow_up':['Replace every MIGRATION_REQUIRES_HUMAN_REFINEMENT acceptance testability placeholder with a project-specific observable and pass condition.','Reassess all risks with inherent and residual assessments plus evidenced mitigation actions.','Review decisions, assumptions, questions and change history against the strict v2.2.0 typed model.','Re-run evidence integrity check and capture missing/stale evidence.','Re-approve all migrated contracts; migration deliberately resets approval to DRAFT.','Run validator, plan quality assessment and PG0-PG8 before establishing a new baseline.']}
 (out/'MIGRATION-REPORT-v4.2.0.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 print(json.dumps(report,ensure_ascii=False,indent=2)); return 0
if __name__=='__main__': raise SystemExit(main())
