import json, shutil, subprocess, sys, tempfile, unittest
from types import SimpleNamespace
from pathlib import Path
HERE=Path(__file__).resolve().parent
FIX=HERE/'fixtures'/'valid-bundle'
VALIDATOR=HERE/'validate_contract_bundle.py'
sys.path.insert(0, str(HERE))
from validate_contract_bundle import validate_bundle
class ContractBundleTests(unittest.TestCase):
 def setUp(self):
  self.tmp=Path(tempfile.mkdtemp())/'bundle'; shutil.copytree(FIX,self.tmp)
  self.manifest=self.tmp/'execution-plan.json'
 def tearDown(self): shutil.rmtree(self.tmp.parent,ignore_errors=True)
 def runv(self,baseline=False):
  errors, warnings, _ = validate_bundle(self.manifest, require_baseline=baseline)
  return SimpleNamespace(returncode=1 if errors else 0, stdout="\n".join(errors + warnings), stderr="")
 def edit(self,rel,fn):
  p=self.tmp/rel; d=json.loads(p.read_text()); fn(d); p.write_text(json.dumps(d,indent=2))
 def test_valid_draft_bundle(self): self.assertEqual(self.runv().returncode,0,self.runv().stdout+self.runv().stderr)
 def test_missing_mandatory_criterion_coverage(self):
  self.edit('contracts/verification/VC-API-SALES-001.json',lambda d:d.update(criterion_coverage=d['criterion_coverage'][:-1]))
  self.assertNotEqual(self.runv().returncode,0)
 def test_missing_execution_contract_blocks_baseline(self):
  self.edit('execution-plan.json',lambda d:d.update(execution_contracts=[]))
  self.assertNotEqual(self.runv(baseline=True).returncode,0)
 def test_unknown_criterion_is_rejected(self):
  self.edit('contracts/verification/VC-API-SALES-001.json',lambda d:d['criterion_coverage'].append({'criterion_id':'AC-X','verification_method_refs':['VM-INSPECT-SCHEMA'],'required_evidence_refs':[],'result_rule':'x'}))
  self.assertNotEqual(self.runv().returncode,0)
 def test_path_traversal_rejected(self):
  self.edit('execution-plan.json',lambda d:d['work_packages'][0]['contract_ref'].update(path='../outside.json'))
  self.assertNotEqual(self.runv().returncode,0)
 def test_wrong_pinned_revision_rejected(self):
  self.edit('contracts/execution/EC-API-SALES-001.json',lambda d:d['work_package_ref'].update(contract_revision=2))
  self.assertNotEqual(self.runv().returncode,0)
 def test_dependency_cycle_rejected(self):
  # Add a second WP by cloning the first and introduce a cycle; validator must detect missing or cyclic links.
  self.edit('contracts/work-packages/WP-API-SALES-001.json',lambda d:d.update(dependency_refs=[{'id':'WP-API-SALES-001','revision':1,'dependency_type':'TECHNICAL','reason':'self'}]))
  self.assertNotEqual(self.runv().returncode,0)
 def test_baseline_requires_all_gates(self):
  self.assertNotEqual(self.runv(baseline=True).returncode,0)
 def test_contract_status_not_approved_for_baseline(self):
  self.edit('contracts/work-packages/WP-API-SALES-001.json',lambda d:d.update(contract_status='DRAFT'))
  self.assertNotEqual(self.runv(baseline=True).returncode,0)
 def test_duplicate_evidence_id_rejected_by_schema_or_semantics(self):
  self.edit('execution-plan.json',lambda d:d.update(evidence_registry=[{'evidence_id':'EV-1','evidence_type':'FILE','locator':'evidence/source-review.md','created_at':'2026-12-27T09:00:00+03:00','produced_by':'test','status':'CURRENT','result':'PASS','requirement_ids':[],'acceptance_criterion_ids':[],'work_package_ids':[],'planning_gate_ids':[],'limitations':[]},{'evidence_id':'EV-1','evidence_type':'FILE','locator':'evidence/source-review.md','created_at':'2026-12-27T09:00:00+03:00','produced_by':'test','status':'CURRENT','result':'PASS','requirement_ids':[],'acceptance_criterion_ids':[],'work_package_ids':[],'planning_gate_ids':[],'limitations':[]}]))
  self.assertNotEqual(self.runv().returncode,0)
if __name__=='__main__': unittest.main()
