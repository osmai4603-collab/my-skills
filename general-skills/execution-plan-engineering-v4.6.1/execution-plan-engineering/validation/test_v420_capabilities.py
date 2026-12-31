import hashlib, json, shutil, subprocess, sys, tempfile, unittest
from pathlib import Path
HERE=Path(__file__).resolve().parent
FIX=HERE/'fixtures'/'valid-bundle'
VALIDATOR=HERE/'validate_contract_bundle.py'

def dump(p,d): p.parent.mkdir(parents=True,exist_ok=True); p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def load(p): return json.loads(p.read_text(encoding='utf-8'))
def pin(kind,id,rev,sv): return {'contract_type':kind,'id':id,'contract_revision':rev,'schema_version':sv}

class V420Tests(unittest.TestCase):
 def setUp(self):
  self.tmp=Path(tempfile.mkdtemp())/'bundle'; shutil.copytree(FIX,self.tmp); self.m=self.tmp/'execution-plan.json'
  self.plan=load(self.m); self.wp_path=self.tmp/'contracts/work-packages/WP-API-SALES-001.json'; self.ec_path=self.tmp/'contracts/execution/EC-API-SALES-001.json'; self.vc_path=self.tmp/'contracts/verification/VC-API-SALES-001.json'
 def tearDown(self): shutil.rmtree(self.tmp.parent,ignore_errors=True)
 def runv(self): return subprocess.run([sys.executable,str(VALIDATOR),str(self.m)],capture_output=True,text=True,timeout=20)
 def saveplan(self): dump(self.m,self.plan)
 def add_evidence(self,ids):
  path=self.tmp/'evidence/source-review.md'; digest=hashlib.sha256(path.read_bytes()).hexdigest()
  for eid,cid in ids:
   self.plan['evidence_registry'].append({'evidence_id':eid,'evidence_type':'FILE','locator':'evidence/source-review.md','created_at':'2026-12-27T09:00:00+03:00','produced_by':'fixture reviewer','status':'CURRENT','result':'PASS','requirement_ids':['REQ-SALES-001'],'acceptance_criterion_ids':[cid],'work_package_ids':['WP-API-SALES-001'],'planning_gate_ids':[],'limitations':['Synthetic fixture only.'],'sha256':digest})
 def test_missing_testability_is_rejected(self):
  wp=load(self.wp_path); del wp['acceptance_criteria'][0]['testability']; dump(self.wp_path,wp)
  r=self.runv(); self.assertNotEqual(r.returncode,0); self.assertIn('testability',r.stdout)
 def test_migration_placeholder_is_rejected(self):
  wp=load(self.wp_path); wp['acceptance_criteria'][0]['testability']['pass_condition']='MIGRATION_REQUIRES_HUMAN_REFINEMENT: replace this placeholder with an objective check.'; dump(self.wp_path,wp)
  r=self.runv(); self.assertNotEqual(r.returncode,0); self.assertIn('non-operational',r.stdout)
 def test_untyped_decision_record_is_rejected(self):
  self.plan['decisions']=[{'anything':'goes'}]; self.saveplan(); r=self.runv(); self.assertNotEqual(r.returncode,0)
 def test_current_evidence_requires_digest(self):
  self.add_evidence([('EV-TEST','AC-001')]); self.plan['evidence_registry'][0].pop('sha256'); self.saveplan()
  r=self.runv(); self.assertNotEqual(r.returncode,0); self.assertIn('requires sha256',r.stdout)
 def test_current_evidence_digest_mismatch_is_rejected(self):
  self.add_evidence([('EV-TEST','AC-001')]); self.plan['evidence_registry'][0]['sha256']='0'*64; self.saveplan()
  r=self.runv(); self.assertNotEqual(r.returncode,0); self.assertIn('content hash mismatch',r.stdout)
 def test_history_duplicate_revision_is_rejected(self):
  wp=load(self.wp_path); self.plan['contract_history']=[{'contract_type':'WORK_PACKAGE','contract_id':wp['work_package_id'],'contract_revision':wp['contract_revision'],'schema_version':wp['schema_version'],'path':'contracts/work-packages/WP-API-SALES-001.json','record_status':'SUPERSEDED','archived_at':'2026-12-27T09:00:00+03:00','change_id':'CR-DUP','content_sha256':hashlib.sha256(self.wp_path.read_bytes()).hexdigest()}]; self.saveplan()
  r=self.runv(); self.assertNotEqual(r.returncode,0); self.assertIn('duplicate contract revision identity',r.stdout)
 def test_multiple_execution_and_verification_contracts_aggregate_to_accepted(self):
  wp=load(self.wp_path); wpref=pin('WORK_PACKAGE',wp['work_package_id'],wp['contract_revision'],wp['schema_version'])
  ec=load(self.ec_path); ecref=pin('EXECUTION',ec['execution_contract_id'],ec['contract_revision'],ec['schema_version'])
  ec2=json.loads(json.dumps(ec)); ec2['execution_contract_id']='EC-API-SALES-002'; dump(self.tmp/'contracts/execution/EC-API-SALES-002.json',ec2)
  ecref2=pin('EXECUTION',ec2['execution_contract_id'],ec2['contract_revision'],ec2['schema_version'])
  self.plan['execution_contracts'].append({'execution_contract_id':ec2['execution_contract_id'],'work_package_id':wp['work_package_id'],'contract_ref':{'id':ec2['execution_contract_id'],'revision':ec2['contract_revision'],'schema_version':ec2['schema_version'],'path':'contracts/execution/EC-API-SALES-002.json'}})
  vc1=load(self.vc_path); vc1['criterion_coverage']=vc1['criterion_coverage'][:2]; vc1['verification_contract_id']='VC-API-SALES-001-A'; dump(self.vc_path,vc1); self.plan['verification_contracts'][0]['verification_contract_id']=vc1['verification_contract_id']
  vc2=json.loads(json.dumps(vc1)); vc2['verification_contract_id']='VC-API-SALES-001-B'; vc2['criterion_coverage']=load(self.vc_path)['criterion_coverage'][:2] # reset then narrow below
  original=load(self.vc_path)
  # The fixture had three items; retrieve from package example to construct second VC's single criterion.
  full=load(HERE.parent/'contracts/examples/verification-contract.example.json')
  vc2['criterion_coverage']=[full['criterion_coverage'][2]]; vc2['contract_status']='APPROVED'
  dump(self.tmp/'contracts/verification/VC-API-SALES-001-B.json',vc2)
  self.plan['verification_contracts'].append({'verification_contract_id':vc2['verification_contract_id'],'work_package_id':wp['work_package_id'],'contract_ref':{'id':vc2['verification_contract_id'],'revision':1,'schema_version':'1.0.0','path':'contracts/verification/VC-API-SALES-001-B.json'}})
  # Add exact evidence per criterion.
  self.add_evidence([('EV-AC-001','AC-001'),('EV-AC-002','AC-002'),('EV-AC-003','AC-003')])
  er={'record_type':'EXECUTION_RECORD','schema_version':'1.1.0','execution_record_id':'ER-MULTI-001','work_package_ref':wpref,'execution_contract_ref':ecref,'attempt_number':1,'executor_ref':'executor-agent','execution_status':'SUCCEEDED','actions_performed':[],'change_set':[],'outputs_produced':[],'deviations':[]}
  dump(self.tmp/'records/execution/ER-MULTI-001.json',er)
  er2=json.loads(json.dumps(er)); er2['execution_record_id']='ER-MULTI-002'; er2['execution_contract_ref']=ecref2
  dump(self.tmp/'records/execution/ER-MULTI-002.json',er2)
  self.plan['execution_records']=[{'record_id':'ER-MULTI-001','record_type':'EXECUTION_RECORD','path':'records/execution/ER-MULTI-001.json','schema_version':'1.1.0'},{'record_id':'ER-MULTI-002','record_type':'EXECUTION_RECORD','path':'records/execution/ER-MULTI-002.json','schema_version':'1.1.0'}]
  vr_refs=[]
  for idx,(vc,criteria) in enumerate([(vc1,['AC-001','AC-002']),(vc2,['AC-003'])],1):
   cid=vc['verification_contract_id']; vref=pin('VERIFICATION',cid,1,'1.0.0'); vid=f'VR-MULTI-00{idx}'
   vr={'record_type':'VERIFICATION_RECORD','schema_version':'1.1.0','verification_record_id':vid,'work_package_ref':wpref,'verification_contract_ref':vref,'execution_record_refs':[{'record_type':'EXECUTION_RECORD','id':'ER-MULTI-001','schema_version':'1.1.0'},{'record_type':'EXECUTION_RECORD','id':'ER-MULTI-002','schema_version':'1.1.0'}],'verifier_ref':'independent-reviewer','verification_status':'PASSED','criterion_results':[{'criterion_id':c,'result':'PASSED','evidence_refs':[f'EV-{c}'],'rationale':'Verified against the criterion-specific review evidence.'} for c in criteria],'evidence_refs':[f'EV-{c}' for c in criteria],'defects':[],'deviations':[]}
   dump(self.tmp/f'records/verification/{vid}.json',vr); self.plan['verification_records'].append({'record_id':vid,'record_type':'VERIFICATION_RECORD','path':f'records/verification/{vid}.json','schema_version':'1.1.0'}); vr_refs.append({'record_type':'VERIFICATION_RECORD','id':vid,'schema_version':'1.1.0'})
  decision={'record_type':'COMPLETION_DECISION','schema_version':'1.1.0','completion_decision_id':'CD-MULTI-001','work_package_ref':wpref,'execution_contract_refs':[ecref,ecref2],'verification_contract_refs':[pin('VERIFICATION',vc1['verification_contract_id'],1,'1.0.0'),pin('VERIFICATION',vc2['verification_contract_id'],1,'1.0.0')],'aggregation_policy':'ALL_REFERENCED_CONTRACTS_AND_MANDATORY_CRITERIA_MUST_PASS','execution_record_refs':[{'record_type':'EXECUTION_RECORD','id':'ER-MULTI-001','schema_version':'1.1.0'},{'record_type':'EXECUTION_RECORD','id':'ER-MULTI-002','schema_version':'1.1.0'}],'verification_record_refs':vr_refs,'decision_status':'ACCEPTED','decision_rationale':'All execution contracts and verification contracts passed; all mandatory criteria are covered.','unresolved_items':[],'waiver_refs':[],'decided_by':'release-authority','decided_at':'2026-12-27T12:00:00+03:00'}
  dump(self.tmp/'records/completion/CD-MULTI-001.json',decision); self.plan['completion_decisions']=[{'record_id':'CD-MULTI-001','record_type':'COMPLETION_DECISION','path':'records/completion/CD-MULTI-001.json','schema_version':'1.1.0'}]
  self.saveplan(); r=self.runv(); self.assertEqual(r.returncode,0,r.stdout+r.stderr)
  # Missing a record for any selected EC or VC must invalidate the aggregate acceptance.
  decision_path=self.tmp/'records/completion/CD-MULTI-001.json'; broken=load(decision_path)
  broken['execution_record_refs']=[x for x in broken['execution_record_refs'] if x['id']!='ER-MULTI-002']; dump(decision_path,broken)
  missing_ec=self.runv(); self.assertNotEqual(missing_ec.returncode,0); self.assertIn('lacks a successful Execution Record for contract EC-API-SALES-002',missing_ec.stdout)
  broken['execution_record_refs'].append({'record_type':'EXECUTION_RECORD','id':'ER-MULTI-002','schema_version':'1.1.0'})
  broken['verification_record_refs']=[x for x in broken['verification_record_refs'] if x['id']!='VR-MULTI-002']; dump(decision_path,broken)
  missing_vc=self.runv(); self.assertNotEqual(missing_vc.returncode,0); self.assertIn('lacks a PASSED Verification Record for contract VC-API-SALES-001-B',missing_vc.stdout)
 def test_quality_tool_returns_diagnostic_metrics(self):
  tool=HERE/'assess_plan_quality.py'; r=subprocess.run([sys.executable,str(tool),str(self.m)],capture_output=True,text=True,timeout=10)
  self.assertEqual(r.returncode,0,r.stdout+r.stderr); data=json.loads(r.stdout); self.assertIn('requirement_coverage_pct',data['metrics']); self.assertIn('critical_path_estimated_hours',data)
 def test_intake_tool_does_not_authorize_execution(self):
  tool=HERE/'validate_execution_intake.py'; out=self.tmp/'intake.json'
  r=subprocess.run([sys.executable,str(tool),str(self.m),'--work-package','WP-API-SALES-001','--execution-contract','EC-API-SALES-001','--output',str(out)],capture_output=True,text=True,timeout=10)
  self.assertEqual(r.returncode,0,r.stdout+r.stderr); data=load(out); self.assertFalse(data['execution_authorized']); self.assertFalse(data['authority_expansion_permitted'])
  safety_validator=HERE.parents[1]/'execution-safety'/'validation'/'validate_tca_intake.py'
  checked=subprocess.run([sys.executable,str(safety_validator),str(out),'--bundle-root',str(self.tmp)],capture_output=True,text=True,timeout=10)
  self.assertEqual(checked.returncode,0,checked.stdout+checked.stderr)
  data['allowed_actions'].append('UNAUTHORIZED_EXTRA_ACTION'); dump(out,data)
  tampered=subprocess.run([sys.executable,str(safety_validator),str(out),'--bundle-root',str(self.tmp)],capture_output=True,text=True,timeout=10)
  self.assertNotEqual(tampered.returncode,0); self.assertIn('differs from the source Execution Contract',tampered.stdout)
if __name__=='__main__': unittest.main()
