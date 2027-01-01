from __future__ import annotations
import copy
import json
import tempfile
import unittest
import subprocess
import sys
from pathlib import Path

from validate_contracts import validate_contract, validate_contract_set, validate_execution_record, validate_verification_record
from lifecycle_control import validate_lifecycle_transition, compute_progress_and_variance, generate_post_execution_review, analyze_change_impact

BASE = Path(__file__).parent.parent / 'templates' / 'contracts'
def load(name): return json.loads((BASE / name).read_text(encoding='utf-8'))

class ContractSetHardeningTests(unittest.TestCase):
    def setUp(self):
        self.wp = load('work-package.example.json')
        self.ex = load('execution-contract.example.json')
        self.ver = load('verification-contract.example.json')

    def test_valid_three_contract_set_passes(self):
        self.assertEqual(validate_contract_set(self.wp, self.ex, self.ver), [])

    def test_plan_identity_mismatch_rejected_for_each_downstream_contract(self):
        for contract in (self.ex, self.ver):
            bad = copy.deepcopy(contract); bad['plan_id'] = 'PLAN-OTHER'
            pair = (self.ex, self.ver) if contract is self.ex else (self.ex, bad)
            if contract is self.ex: pair = (bad, self.ver)
            self.assertTrue(any('plan_id' in e for e in validate_contract_set(self.wp, *pair)))

    def test_plan_version_mismatch_rejected(self):
        bad = copy.deepcopy(self.ver); bad['plan_version'] = '2.0.0'
        self.assertTrue(any('plan_version' in e for e in validate_contract_set(self.wp, self.ex, bad)))

    def test_duplicate_acceptance_criterion_rejected(self):
        self.wp['acceptance_criteria'].append(copy.deepcopy(self.wp['acceptance_criteria'][0]))
        self.assertTrue(any('duplicate acceptance' in e for e in validate_contract_set(self.wp, self.ex, self.ver)))

    def test_duplicate_verification_coverage_rejected(self):
        self.ver['criterion_coverage'].append(copy.deepcopy(self.ver['criterion_coverage'][0]))
        self.assertTrue(any('duplicate criterion coverage' in e for e in validate_contract_set(self.wp, self.ex, self.ver)))

    def test_acceptance_criterion_cannot_reference_unknown_requirement(self):
        self.wp['acceptance_criteria'][0]['requirement_ids'] = ['REQ-999']
        self.assertTrue(any('unknown requirements' in e for e in validate_contract_set(self.wp, self.ex, self.ver)))

    def test_execution_action_id_must_be_unique(self):
        self.ex['allowed_actions'].append(copy.deepcopy(self.ex['allowed_actions'][0]))
        self.assertTrue(any('duplicate allowed action' in e for e in validate_contract('execution', self.ex)))

    def test_execution_record_example_is_schema_valid(self):
        self.assertEqual(validate_contract('execution-record', load('execution-record.example.json')), [])

    def test_verification_record_example_is_schema_valid_and_linked(self):
        record=load('verification-record.example.json')
        execution=load('execution-record.example.json')
        self.assertEqual(validate_contract('verification-record', record), [])
        self.assertEqual(validate_verification_record(record, execution, self.ver), [])

    def test_execution_record_plan_linkage_rejects_stale_revision(self):
        record = load('execution-record.example.json')
        plan = {'plan_id':'PLAN-EXAMPLE','plan_version':'1.0.0','work_packages':[{'work_package_id':'P1-01','contract_revision':2}]}
        self.assertTrue(any('revision' in e for e in validate_execution_record(record, plan)))

    def test_verification_record_must_match_execution_and_verification_contract(self):
        execution = load('execution-record.example.json')
        contract = self.ver
        record = {'work_package_id':'P1-01','execution_record_ref':execution['record_id'],
                  'verification_contract_ref':contract['verification_contract_id'], 'executor':'Implementer-A',
                  'overall_verdict':'PASS','completion_decision':{'decision':'ACCEPTED'},
                  'criterion_results':[{'criterion_id':'AC-001','verdict':'PASS','evidence_refs':['evidence/report.txt']}]} 
        errors = validate_verification_record(record, execution, contract)
        self.assertEqual(errors, [])
        record['criterion_results'][0]['criterion_id']='AC-999'
        self.assertTrue(any('exactly match' in e for e in validate_verification_record(record, execution, contract)))

    def test_verification_evidence_reference_must_resolve_under_root(self):
        record = {'criterion_results':[{'criterion_id':'AC-001','evidence_refs':['missing.txt']}],
                  'completion_decision':{'decision':'ACCEPTED'},'overall_verdict':'PASS'}
        with tempfile.TemporaryDirectory() as tmp:
            self.assertTrue(any('does not resolve' in e for e in validate_verification_record(record, evidence_root=Path(tmp))))

    def test_verification_evidence_reference_resolves_to_nonempty_fixture(self):
        record=load('verification-record.example.json')
        execution=load('execution-record.example.json')
        fixtures=Path(__file__).parent/'fixtures'
        self.assertEqual(validate_verification_record(record, execution, self.ver, fixtures), [])

class LifecycleHardeningTests(unittest.TestCase):
    def plan(self):
        return {'sources':['source.md'], 'requirements':[{'requirement_id':'REQ-001'}],
                'work_packages':[{'work_package_id':'P1-01','status':'DONE'}], 'status':'COMPLETED',
                'verification_records':[{'work_package_id':'P1-01','overall_verdict':'PASS',
                 'completion_decision':{'decision':'ACCEPTED'}}]}

    def test_backward_transition_requires_authorized_rework(self):
        p=self.plan()
        self.assertTrue(any('backward transition' in e for e in validate_lifecycle_transition('POST_EXECUTION_REVIEW','PLAN_INITIATION',p)))
        p['lifecycle_control']={'rework_authorized':True,'change_id':'CHG-1','rework_reason':'Requirement changed'}
        self.assertEqual(validate_lifecycle_transition('POST_EXECUTION_REVIEW','ACCEPTANCE_AND_CLOSURE',p), [])

    def test_closure_requires_accepted_verification_record(self):
        p=self.plan(); p['verification_records']=[]
        self.assertTrue(any('accepted PASS Verification Records' in e for e in validate_lifecycle_transition('PROGRESS_AND_VARIANCE_CONTROL','ACCEPTANCE_AND_CLOSURE',p)))

    def test_review_not_complete_with_unfinished_work(self):
        p=self.plan(); p['work_packages'][0]['status']='IN_PROGRESS'
        self.assertEqual(generate_post_execution_review(p)['review_status'], 'BLOCKED')

    def test_review_not_complete_without_accepted_verification(self):
        p=self.plan(); p['verification_records']=[]
        self.assertEqual(generate_post_execution_review(p)['review_status'], 'BLOCKED')

    def test_negative_actual_measurement_is_rejected(self):
        p=self.plan(); p['work_packages'][0]['actual_effort']=-1
        with self.assertRaises(ValueError): compute_progress_and_variance(p)

    def test_zero_is_observed_not_missing(self):
        p=self.plan(); p['work_packages'][0]['actual_effort']=0; p['work_packages'][0]['actual_duration']=0
        result=compute_progress_and_variance(p, {'planned_effort_hours':4,'planned_duration':3})
        self.assertEqual(result['effort']['actual'],0)
        self.assertEqual(result['effort']['variance'],-4)
        self.assertEqual(result['effort']['measurement_status'],'OBSERVED')

    def test_missing_measurement_is_not_forged_as_zero_variance(self):
        p=self.plan()
        result=compute_progress_and_variance(p, {'planned_effort_hours':4,'planned_duration':3})
        self.assertIsNone(result['effort']['variance'])
        self.assertEqual(result['effort']['measurement_status'],'NOT_RECORDED')

    def test_change_impact_stales_only_linked_evidence_when_apply_enabled(self):
        p=self.plan(); p['work_packages'][0]['requirement_ids']=['REQ-001']
        p['evidence_registry']=[{'evidence_id':'EV-1','work_package_ids':['P1-01'],'freshness':'CURRENT'},
                                {'evidence_id':'EV-2','work_package_ids':['P9-99'],'freshness':'CURRENT'}]
        analyze_change_impact(p, changed_req_ids=['REQ-001'], apply_stale=True)
        self.assertEqual(p['evidence_registry'][0]['freshness'],'STALE')
        self.assertEqual(p['evidence_registry'][1]['freshness'],'CURRENT')

    def test_impact_cli_persists_stale_status_atomically(self):
        plan={'plan_id':'PLAN-CLI','plan_version':'1.0.0',
              'work_packages':[{'work_package_id':'P1-01','requirement_ids':['REQ-001'],
                                'acceptance_criteria':[{'criterion_id':'AC-001'}]}],
              'evidence_registry':[{'evidence_id':'EV-1','work_package_ids':['P1-01'],
                                    'criterion_ids':['AC-001'],'freshness':'CURRENT'}]}
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/'plan.json'; path.write_text(json.dumps(plan),encoding='utf-8')
            script=Path(__file__).with_name('lifecycle_control.py')
            result=subprocess.run([sys.executable,str(script),'impact',str(path),'--req','REQ-001','--apply-stale'],capture_output=True,text=True)
            self.assertEqual(result.returncode,0,result.stdout+result.stderr)
            updated=json.loads(path.read_text(encoding='utf-8'))
            self.assertEqual(updated['evidence_registry'][0]['freshness'],'STALE')

if __name__ == '__main__': unittest.main()
