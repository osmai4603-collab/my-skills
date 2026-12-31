#!/usr/bin/env python3
"""Native TCA Intake 1.2.0 generation and source-projection tests."""
import json, subprocess, sys, tempfile, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
V=ROOT/'execution-plan-engineering'/'validation'
FIX=V/'fixtures'/'valid-bundle-v460'
GEN=V/'validate_execution_intake.py'
CHECK=ROOT/'execution-safety'/'validation'/'validate_tca_intake.py'
class IntakeV460Tests(unittest.TestCase):
 def setUp(self):
  import shutil
  self.tmp=tempfile.TemporaryDirectory(); self.root=Path(self.tmp.name); self.bundle=self.root/'bundle'; shutil.copytree(FIX,self.bundle); self.out=self.root/'intake.json'
 def tearDown(self): self.tmp.cleanup()
 def generate(self): return subprocess.run([sys.executable,str(GEN),str(self.bundle/'execution-plan.json'),'--work-package','WP-API-SALES-001','--execution-contract','EC-API-SALES-001','--output',str(self.out)],capture_output=True,text=True,timeout=30)
 def test_native_intake_12_projection_and_safety_validation(self):
  r=self.generate(); self.assertEqual(r.returncode,0,r.stdout+r.stderr)
  d=json.loads(self.out.read_text()); self.assertEqual(d['schema_version'],'1.2.0')
  self.assertTrue(all(isinstance(x,dict) and x.get('action_id') for x in d['allowed_actions']))
  self.assertTrue(all(isinstance(x,dict) and x.get('resource_id') for x in d['protected_resources']))
  check=subprocess.run([sys.executable,str(CHECK),str(self.out),'--bundle-root',str(self.bundle)],capture_output=True,text=True,timeout=30)
  self.assertEqual(check.returncode,0,check.stdout+check.stderr)
  self.assertFalse(d['execution_authorized']); self.assertFalse(d['authority_expansion_permitted'])
 def test_tampered_action_projection_is_rejected(self):
  r=self.generate(); self.assertEqual(r.returncode,0,r.stdout+r.stderr)
  d=json.loads(self.out.read_text()); d['allowed_actions'][0]['description']='forged display description'
  self.out.write_text(json.dumps(d))
  check=subprocess.run([sys.executable,str(CHECK),str(self.out),'--bundle-root',str(self.bundle)],capture_output=True,text=True,timeout=30)
  self.assertNotEqual(check.returncode,0); self.assertIn('allowed_actions differs',check.stdout)
 def test_duplicate_action_ids_in_contract_are_rejected(self):
  # The native bundle validator catches action identity duplication before intake is emitted.
  contract=self.bundle/'contracts/execution/EC-API-SALES-001.json'; d=json.loads(contract.read_text())
  d['allowed_actions'][1]['action_id']=d['allowed_actions'][0]['action_id']; contract.write_text(json.dumps(d))
  # The manifest pin also freezes source bytes; generator must not bless malformed or tampered data.
  r=self.generate(); self.assertNotEqual(r.returncode,0)
if __name__=='__main__': unittest.main(verbosity=2)
