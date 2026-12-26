from __future__ import annotations
import copy, hashlib, json, tempfile, unittest
from pathlib import Path
from jsonschema import Draft202012Validator
from validation.validate_audit_report import validate
from evaluation.snapshot_readonly import inventory, tree_sha256

ROOT=Path(__file__).resolve().parents[1]
SCHEMA=ROOT/'contracts/plan-audit-report.schema.json'
SAMPLE=json.loads((ROOT/'examples/sample-audit-report.json').read_text(encoding='utf-8'))
CATALOG=json.loads((ROOT/'references/criteria-catalog.json').read_text(encoding='utf-8'))
POLICY=json.loads((ROOT/'profiles/profile-policy.json').read_text(encoding='utf-8'))
GATE_MAP=json.loads((ROOT/'references/gate-criteria-map.json').read_text(encoding='utf-8'))['gates']


TEST_EVIDENCE_ROOT=Path(tempfile.mkdtemp(prefix='auditor-v2-readonly-test-'))
(TEST_EVIDENCE_ROOT/'read-only').mkdir(exist_ok=True)
TEST_SOURCE_ROOT=Path(tempfile.mkdtemp(prefix='auditor-v2-source-tree-'))
(TEST_SOURCE_ROOT/'plan').mkdir(exist_ok=True)
(TEST_SOURCE_ROOT/'plan'/'execution-plan.json').write_text('{\"plan_id\":\"synthetic\"}\n',encoding='utf-8')
_BASELINE_ENTRIES=inventory(TEST_SOURCE_ROOT)
_BASELINE_TREE=tree_sha256(_BASELINE_ENTRIES)
_BASELINE_SNAPSHOT=TEST_EVIDENCE_ROOT/'read-only'/'source-tree-before.json'
_BASELINE_DATA={'snapshot_version':'1.0.0','root_name':TEST_SOURCE_ROOT.name,'tree_sha256':_BASELINE_TREE,'entries':_BASELINE_ENTRIES}
_BASELINE_SNAPSHOT.write_text(json.dumps(_BASELINE_DATA,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
_BASELINE_SHA=hashlib.sha256(_BASELINE_SNAPSHOT.read_bytes()).hexdigest()
_READONLY_PROOF=TEST_EVIDENCE_ROOT/'read-only'/'verification.json'
_READONLY_PROOF_DATA={'verification_schema_version':'1.0.0','status':'UNCHANGED','root_name':TEST_SOURCE_ROOT.name,
 'verified_at':'2026-12-26T20:00:00Z','baseline_snapshot_sha256':_BASELINE_SHA,
 'baseline_tree_sha256':_BASELINE_TREE,'current_tree_sha256':_BASELINE_TREE,'added':[],'removed':[],'changed':[]}
_READONLY_PROOF.write_text(json.dumps(_READONLY_PROOF_DATA,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
_READONLY_SHA=hashlib.sha256(_READONLY_PROOF.read_bytes()).hexdigest()


def positive_report():
    """Build a fully linked synthetic positive report; never represents a real plan."""
    r=copy.deepcopy(SAMPLE)
    r['verdict']='AUDIT_PASSED'; r['readiness']='PLAN_BASELINE_READY'
    r['compatibility']['compatibility_status']='COMPATIBLE'
    r['scope']['sources_unavailable']=[]; r['scope']['areas_not_assessed']=[]
    r['scope']['read_only_preservation']='CONFIRMED'
    r['scope']['read_only_snapshot_ref']='E-SOURCE-TREE-SNAPSHOT'
    r['scope']['read_only_verification_ref']='E-READONLY-VERIFICATION'
    r['audit_context']['independent_review']=True
    r['findings']=[]
    ev=[]
    checks=[]
    for c in CATALOG['criteria']:
        cid=c['criterion_id']; eid=f'E-{cid}'
        checks.append({
            'criterion_id':cid,'applicability':'APPLICABLE',
            'applicability_rationale':'Criterion applies to this synthetic fully specified validation fixture.',
            'mandatory':True,'verification_status':'VERIFIED',
            'assessment':'Synthetic evidence supports the criterion for validator testing only.',
            'evidence_refs':[eid],'finding_ids':[],'limitations':['Synthetic test fixture, not production evidence.']
        })
        ev.append({
            'evidence_id':eid,'evidence_type':'SYNTHETIC_TEST_EVIDENCE','locator':f'fixture://{eid}',
            'locator_type':'ARTIFACT_ID','status':'CURRENT','collected_at':'2026-12-26T20:00:00Z',
            'source_revision':'synthetic-plan-revision-1','sha256':None,'producer':'Unit test generator',
            'environment':'Isolated unit test','result':'PASS','criterion_refs':[cid],
            'gate_refs':[],'finding_refs':[],'limitations':['Synthetic; does not prove real plan quality.']
        })
    r['checks']=checks
    ev.append({'evidence_id':'E-SOURCE-TREE-SNAPSHOT','evidence_type':'SOURCE_TREE_SNAPSHOT',
               'locator':'read-only/source-tree-before.json','locator_type':'LOCAL_PATH','status':'CURRENT',
               'collected_at':'2026-12-26T19:59:00Z','source_revision':_BASELINE_TREE,
               'sha256':_BASELINE_SHA,'producer':'Read-only snapshot test utility','environment':'Isolated unit-test fixture',
               'result':'PASS','criterion_refs':[],'gate_refs':[],'finding_refs':[],
               'limitations':['Synthetic baseline snapshot for validator unit tests only.']})
    ev.append({'evidence_id':'E-READONLY-VERIFICATION','evidence_type':'READ_ONLY_VERIFICATION',
               'locator':'read-only/verification.json','locator_type':'LOCAL_PATH','status':'CURRENT',
               'collected_at':'2026-12-26T20:00:00Z','source_revision':_READONLY_PROOF_DATA['current_tree_sha256'],
               'sha256':_READONLY_SHA,'producer':'Read-only snapshot test utility','environment':'Isolated unit-test fixture',
               'result':'PASS','criterion_refs':[],'gate_refs':[],'finding_refs':[],
               'limitations':['Synthetic unit-test proof only; not evidence from a real audited project.']})
    gates=[]
    for gid, mapped in GATE_MAP.items():
        eid=f'E-{gid}'
        gates.append({'gate_id':gid,'status':'PASS','evidence_refs':[eid],
                      'assessment':'Synthetic gate evidence linked to the gate and mapped criterion.',
                      'assessed_by':'Independent validator test fixture',
                      **({'decision_authority':'Authorized project owner','decision_reference':'APPROVAL-TEST-001'} if gid=='PG8' else {})})
        ev.append({'evidence_id':eid,'evidence_type':'SYNTHETIC_GATE_EVIDENCE','locator':f'fixture://{eid}',
                   'locator_type':'ARTIFACT_ID','status':'CURRENT','collected_at':'2026-12-26T20:00:00Z',
                   'source_revision':'synthetic-plan-revision-1','sha256':None,'producer':'Unit test generator',
                   'environment':'Isolated unit test','result':'PASS','criterion_refs':[mapped[0]],
                   'gate_refs':[gid],'finding_refs':[],'limitations':['Synthetic; does not prove real gate readiness.']})
    r['planning_gates']=gates; r['evidence_index']=ev
    r['summary']={
      'criteria_total':len(checks),'criteria_verified':len(checks),'criteria_partial':0,'criteria_unverified':0,
      'findings_total':0,'critical_findings':0,'high_findings':0,'medium_findings':0,'low_findings':0,'observation_findings':0
    }
    r['limitations']=['Synthetic validator test fixture only. No real plan or environment was audited.']
    return r


class AuditReportValidationTests(unittest.TestCase):
    def setUp(self): self.sample=copy.deepcopy(SAMPLE)

    def test_schema_is_valid_draft_2020_12(self):
        Draft202012Validator.check_schema(json.loads(SCHEMA.read_text(encoding='utf-8')))

    def test_sample_report_is_valid(self):
        self.assertEqual(validate(self.sample,SCHEMA),[])

    def test_valid_full_baseline_ready_report_passes(self):
        self.assertEqual(validate(positive_report(),SCHEMA,TEST_EVIDENCE_ROOT,source_root=TEST_SOURCE_ROOT,source_snapshot_path=_BASELINE_SNAPSHOT),[])

    def test_baseline_readiness_requires_verifiable_read_only_evidence(self):
        r=positive_report()
        errors=validate(r,SCHEMA)
        self.assertTrue(any('read-only verification' in e or 'evidence_root is required' in e for e in errors))

    def test_baseline_readiness_rechecks_live_source_tree_against_snapshot(self):
        r=positive_report()
        source_file=TEST_SOURCE_ROOT/'plan'/'execution-plan.json'
        source_file.write_text('{\"plan_id\":\"changed\"}\n',encoding='utf-8')
        errors=validate(r,SCHEMA,TEST_EVIDENCE_ROOT,source_root=TEST_SOURCE_ROOT,source_snapshot_path=_BASELINE_SNAPSHOT)
        self.assertTrue(any('source tree changed after snapshot' in e for e in errors))
        source_file.write_text('{\"plan_id\":\"synthetic\"}\n',encoding='utf-8')

    def test_read_only_claim_requires_correct_evidence_type(self):
        r=positive_report(); r['evidence_index'][-10]['evidence_type']='GENERIC_LOG'
        errors=validate(r,SCHEMA,TEST_EVIDENCE_ROOT)
        self.assertTrue(any('must be READ_ONLY_VERIFICATION' in e for e in errors))

    def test_read_only_proof_rejects_changed_tree_even_with_current_hash(self):
        r=positive_report()
        proof=json.loads(_READONLY_PROOF.read_text(encoding='utf-8')); proof['status']='CHANGED'
        _READONLY_PROOF.write_text(json.dumps(proof,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        r['evidence_index'][-10]['sha256']=hashlib.sha256(_READONLY_PROOF.read_bytes()).hexdigest()
        errors=validate(r,SCHEMA,TEST_EVIDENCE_ROOT,source_root=TEST_SOURCE_ROOT,source_snapshot_path=_BASELINE_SNAPSHOT)
        self.assertTrue(any('status UNCHANGED' in e for e in errors))
        _READONLY_PROOF.write_text(json.dumps(_READONLY_PROOF_DATA,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

    def test_legacy_false_pass_all_mandatory_false_is_rejected(self):
        r=positive_report()
        for c in r['checks']: c['mandatory']=False
        self.assertTrue(any('contradicts authoritative profile policy' in e for e in validate(r,SCHEMA)))

    def test_false_pass_all_not_assessed_is_rejected(self):
        r=positive_report()
        for c in r['checks']:
            c['verification_status']='NOT_ASSESSED'; c['evidence_refs']=[]; c['mandatory']=False
        # Update summary so only policy/readiness/verification invariants remain under test.
        r['summary']['criteria_verified']=0; r['summary']['criteria_unverified']=75
        errors=validate(r,SCHEMA)
        self.assertTrue(any('mandatory=' in e or 'is not VERIFIED' in e for e in errors))

    def test_full_audit_requires_all_profile_criteria(self):
        r=positive_report(); r['checks'].pop()
        self.assertTrue(any('missing profile-mandatory criteria' in e for e in validate(r,SCHEMA)))

    def test_report_cannot_weaken_criterion_mandatory_flag(self):
        r=positive_report(); r['checks'][0]['mandatory']=False
        self.assertTrue(any('contradicts authoritative profile policy' in e for e in validate(r,SCHEMA)))

    def test_not_applicable_requires_substantive_rationale(self):
        r=copy.deepcopy(self.sample)
        c=r['checks'][0]; c['applicability']='NOT_APPLICABLE'; c['verification_status']='NOT_APPLICABLE'; c['applicability_rationale']='Not needed.'
        errors=validate(r,SCHEMA)
        self.assertTrue(any('35 characters' in e or 'minLength' in e or 'rationale is too short' in e for e in errors))

    def test_verified_criterion_requires_explicit_criterion_evidence_link(self):
        r=positive_report(); r['evidence_index'][0]['criterion_refs']=['EPA-002']
        self.assertTrue(any('does not explicitly support criterion EPA-001' in e for e in validate(r,SCHEMA)))

    def test_verified_criterion_rejects_stale_evidence(self):
        r=positive_report(); r['evidence_index'][0]['status']='STALE'
        self.assertTrue(any('stale/failed/unknown evidence' in e for e in validate(r,SCHEMA)))

    def test_pass_gate_requires_evidence_to_link_gate_and_criterion(self):
        r=positive_report(); r['evidence_index'][-1]['gate_refs']=[]
        self.assertTrue(any('not explicitly linked to PG8' in e for e in validate(r,SCHEMA)))

    def test_pass_gate_rejects_unmapped_evidence(self):
        r=positive_report(); r['evidence_index'][-1]['criterion_refs']=['EPA-020']
        self.assertTrue(any('does not support any criterion mapped to PG8' in e for e in validate(r,SCHEMA)))

    def test_pass_gate_without_evidence_is_rejected(self):
        r=positive_report(); r['planning_gates'][0]['evidence_refs']=[]
        self.assertTrue(any('PG0 is PASS without evidence' in e for e in validate(r,SCHEMA)))

    def test_baseline_readiness_requires_all_nine_gates(self):
        r=positive_report(); r['planning_gates'].pop()
        self.assertTrue(any('requires exactly PG0 through PG8' in e for e in validate(r,SCHEMA)))

    def test_baseline_readiness_rejects_unassessed_scope(self):
        r=positive_report(); r['scope']['areas_not_assessed']=['Missing source authority review']
        self.assertTrue(any('cannot coexist with unavailable sources or unassessed areas' in e for e in validate(r,SCHEMA)))

    def test_baseline_readiness_rejects_incompatible_planner(self):
        r=positive_report(); r['compatibility']['compatibility_status']='PARTIALLY_COMPATIBLE'
        self.assertTrue(any('requires COMPATIBLE' in e for e in validate(r,SCHEMA)))

    def test_critical_finding_cannot_be_marked_nonblocking(self):
        r=positive_report()
        finding={'finding_id':'EPA-F-001','title':'Critical defect','description':'Synthetic critical defect.',
          'criterion_ids':['EPA-001'],'location':'fixture','evidence_refs':['E-EPA-001'],
          'verification_status':'VERIFIED','severity':'CRITICAL','blocking':False,
          'blocking_rationale':'The finding is marked incorrectly as nonblocking despite critical severity.',
          'impact':'Would invalidate readiness.','confidence':'HIGH','priority':'P0',
          'recommendation':'Correct the defect.','owner_role':'Planner','closure_evidence':'Retest and evidence.'}
        r['findings']=[finding]; r['checks'][0]['finding_ids']=['EPA-F-001']; r['evidence_index'][0]['finding_refs']=['EPA-F-001']
        r['verdict']='AUDIT_PASSED_WITH_NONBLOCKING_FINDINGS'; r['readiness']='PLAN_BASELINE_NOT_READY'
        r['summary'].update({'findings_total':1,'critical_findings':1})
        self.assertTrue(any('must be blocking' in e for e in validate(r,SCHEMA)))

    def test_nonblocking_verdict_rejects_blocking_finding(self):
        r=positive_report()
        f={'finding_id':'EPA-F-001','title':'Blocked issue','description':'A blocked defect.',
          'criterion_ids':['EPA-001'],'location':'fixture','evidence_refs':['E-EPA-001'],
          'verification_status':'VERIFIED','severity':'MEDIUM','blocking':True,
          'blocking_rationale':'This medium severity issue still prevents baseline approval due to its material impact.',
          'impact':'Material blocker.','confidence':'HIGH','priority':'P1',
          'recommendation':'Resolve and retest.','owner_role':'Planner','closure_evidence':'Verified closure.'}
        r['findings']=[f]; r['checks'][0]['finding_ids']=['EPA-F-001']; r['evidence_index'][0]['finding_refs']=['EPA-F-001']
        r['verdict']='AUDIT_PASSED_WITH_NONBLOCKING_FINDINGS'; r['readiness']='PLAN_BASELINE_NOT_READY'
        r['summary'].update({'findings_total':1,'medium_findings':1})
        self.assertTrue(any('cannot contain blocking findings' in e for e in validate(r,SCHEMA)))

    def test_failed_verdict_requires_verified_blocking_finding(self):
        r=copy.deepcopy(self.sample); r['verdict']='AUDIT_FAILED'; r['readiness']='PLAN_BASELINE_NOT_READY'; r['findings']=[]
        r['summary']['findings_total']=0; r['summary']['critical_findings']=0; r['summary']['high_findings']=0; r['summary']['medium_findings']=0; r['summary']['low_findings']=0; r['summary']['observation_findings']=0
        self.assertTrue(any('requires at least one verified blocking finding' in e for e in validate(r,SCHEMA)))

    def test_execution_authorization_must_remain_false(self):
        r=positive_report(); r['execution_authorization']=True
        self.assertTrue(any('execution_authorization must always be false' in e for e in validate(r,SCHEMA)))

    def test_draft_cannot_claim_baseline_readiness(self):
        r=positive_report(); r['profile']='DRAFT_PLAN_REVIEW'; r['readiness']='PLAN_BASELINE_READY'
        self.assertTrue(any('baseline readiness requires FULL_PLAN_AUDIT' in e for e in validate(r,SCHEMA)))

    def test_change_impact_requires_prior_audit_and_affected_checks(self):
        r=copy.deepcopy(self.sample); r['profile']='PLAN_CHANGE_IMPACT'; r['change_impact']={
          'previous_audit_ref':'previous/audit-report.json','previous_audit_sha256':'a'*64,
          'impact_rationale':'Task T-04 changes the acceptance contract and linked dependencies.',
          'affected_criterion_ids':['EPA-057'],'affected_requirement_ids':['REQ-004'],
          'affected_task_ids':['TASK-004'],'affected_gate_ids':['PG5']}
        # Current sample does contain EPA-057; remove it to test exact affected criterion coverage.
        r['checks']=[c for c in r['checks'] if c['criterion_id']!='EPA-057']
        errors=validate(r,SCHEMA)
        self.assertTrue(any('every affected criterion must have a check' in e or 'missing profile-mandatory' in e for e in errors))

    def test_path_traversal_locator_is_rejected(self):
        r=positive_report(); e=r['evidence_index'][0]; e['locator_type']='LOCAL_PATH'; e['locator']='../../outside.txt'
        with tempfile.TemporaryDirectory() as td:
            self.assertTrue(any('unsafe evidence locator' in x for x in validate(r,SCHEMA,Path(td))))

    def test_local_evidence_hash_is_checked(self):
        r=positive_report()
        with tempfile.TemporaryDirectory() as td:
            root=Path(td); (root/'proof.txt').write_text('actual proof',encoding='utf-8')
            e=r['evidence_index'][0]; e['locator_type']='LOCAL_PATH'; e['locator']='proof.txt'; e['sha256']='0'*64
            self.assertTrue(any('evidence hash mismatch' in x for x in validate(r,SCHEMA,root)))

    def test_local_evidence_requires_root_to_verify_current(self):
        r=positive_report(); e=r['evidence_index'][0]; e['locator_type']='LOCAL_PATH'; e['locator']='proof.txt'
        self.assertTrue(any('evidence_root is required' in x for x in validate(r,SCHEMA)))

    def test_uri_cannot_be_claimed_current_without_local_snapshot(self):
        r=positive_report(); r['evidence_index'][0]['locator_type']='URI'
        self.assertTrue(any('URI evidence' in x for x in validate(r,SCHEMA)))

    def test_noncurrent_local_evidence_without_root_does_not_crash(self):
        r=copy.deepcopy(self.sample)
        e=r['evidence_index'][0]
        e['locator_type']='LOCAL_PATH'; e['locator']='historical/proof.txt'; e['status']='STALE'; e['result']='PASS'
        # Historical evidence may be inventoried without being treated as current proof.
        errors=validate(r,SCHEMA)
        self.assertIsInstance(errors,list)
        self.assertFalse(any('evidence_root is required' in x for x in errors))

    def test_malformed_prior_audit_root_is_reported_not_crashed(self):
        r=positive_report(); r['profile']='PLAN_CHANGE_IMPACT'; r['readiness']='NOT_DETERMINED'
        core=set(POLICY['profiles']['PLAN_CHANGE_IMPACT']['mandatory_criteria_ids'])
        for c in r['checks']: c['mandatory']=c['criterion_id'] in core
        r['change_impact']={'previous_audit_ref':'prior.json','previous_audit_sha256':'0'*64,
          'impact_rationale':'This revision changes requirement REQ-008 and linked task dependencies.',
          'affected_criterion_ids':['EPA-057'],'affected_requirement_ids':['REQ-008'],
          'affected_task_ids':['TASK-008'],'affected_gate_ids':['PG5']}
        with tempfile.TemporaryDirectory() as td:
            prior=Path(td)/'prior.json'; prior.write_text('[]',encoding='utf-8')
            r['change_impact']['previous_audit_sha256']=hashlib.sha256(prior.read_bytes()).hexdigest()
            errors=validate(r,SCHEMA,previous_audit_path=prior)
            self.assertTrue(any('root must be a JSON object' in x for x in errors))


    def test_pg8_pass_requires_explicit_approval_authority(self):
        r=positive_report(); r['planning_gates'][-1].pop('decision_authority'); r['planning_gates'][-1].pop('decision_reference')
        errors=validate(r,SCHEMA)
        self.assertTrue(any('decision_authority' in e or 'decision_reference' in e for e in errors))

    def test_mandatory_not_applicable_requires_current_supporting_evidence(self):
        r=positive_report(); c=r['checks'][0]
        c['applicability']='NOT_APPLICABLE'; c['verification_status']='NOT_APPLICABLE'
        c['applicability_rationale']='This criterion is outside the bounded fixture scope because the audited plan contains no deployment or operational rollout work.'
        c['evidence_refs']=[]
        self.assertTrue(any('requires evidence supporting non-applicability' in e for e in validate(r,SCHEMA)))

    def test_positive_full_audit_requires_compatible_contract(self):
        r=positive_report(); r['compatibility']['compatibility_status']='NOT_ASSESSED'
        self.assertTrue(any('positive full/handoff verdict requires COMPATIBLE' in e for e in validate(r,SCHEMA)))

    def test_change_impact_verifies_prior_audit_hash_and_identity(self):
        r=positive_report(); r['profile']='PLAN_CHANGE_IMPACT'; r['readiness']='NOT_DETERMINED'
        core=set(POLICY['profiles']['PLAN_CHANGE_IMPACT']['mandatory_criteria_ids'])
        for c in r['checks']: c['mandatory']=c['criterion_id'] in core
        r['change_impact']={'previous_audit_ref':'prior.json','previous_audit_sha256':'0'*64,
          'impact_rationale':'This revision changes requirement REQ-008 and related acceptance criteria and task dependencies.',
          'affected_criterion_ids':['EPA-057'],'affected_requirement_ids':['REQ-008'],
          'affected_task_ids':['TASK-008'],'affected_gate_ids':['PG5']}
        for c in r['checks']:
            if c['criterion_id']=='EPA-057': c['mandatory']=True
        with tempfile.TemporaryDirectory() as td:
            prior=Path(td)/'prior.json'
            prior_data={'schema_version':'2.0.0','audit_id':'PRIOR-001','target_plan':{'plan_id':r['target_plan']['plan_id'],'plan_version':'0.9.0'}}
            prior.write_text(json.dumps(prior_data),encoding='utf-8')
            r['change_impact']['previous_audit_sha256']=hashlib.sha256(prior.read_bytes()).hexdigest()
            errors=validate(r,SCHEMA,previous_audit_path=prior)
            self.assertFalse(any('previous audit' in e for e in errors),errors)
            prior.write_text(prior.read_text()+' ',encoding='utf-8')
            errors=validate(r,SCHEMA,previous_audit_path=prior)
            self.assertTrue(any('previous audit SHA-256 mismatch' in e for e in errors))


    def test_handoff_review_cannot_set_any_overall_readiness(self):
        r=copy.deepcopy(self.sample); r['profile']='EXECUTION_HANDOFF_REVIEW'
        handoff=set(POLICY['profiles']['EXECUTION_HANDOFF_REVIEW']['mandatory_criteria_ids'])
        r['checks']=[c for c in r['checks'] if c['criterion_id'] in handoff]
        for c in r['checks']: c['mandatory']=True
        r['readiness']='PLAN_BASELINE_NOT_READY'
        errors=validate(r,SCHEMA)
        self.assertTrue(any('must use NOT_DETERMINED readiness' in e for e in errors))

    def test_change_impact_cannot_set_any_overall_readiness(self):
        r=copy.deepcopy(self.sample); r['profile']='PLAN_CHANGE_IMPACT'; r['readiness']='PLAN_BASELINE_NOT_READY'
        core=set(POLICY['profiles']['PLAN_CHANGE_IMPACT']['mandatory_criteria_ids'])
        for c in r['checks']: c['mandatory']=c['criterion_id'] in core
        r['change_impact']={'previous_audit_ref':'prior.json','previous_audit_sha256':'0'*64,
          'impact_rationale':'This revision changes requirement REQ-008 and related acceptance criteria and task dependencies.',
          'affected_criterion_ids':[],'affected_requirement_ids':['REQ-008'],'affected_task_ids':['TASK-008'],'affected_gate_ids':[]}
        errors=validate(r,SCHEMA)
        self.assertTrue(any('must use NOT_DETERMINED readiness' in e for e in errors))

    def test_handoff_review_requires_gate_inventory(self):
        r=copy.deepcopy(self.sample); r['profile']='EXECUTION_HANDOFF_REVIEW'
        handoff=set(POLICY['profiles']['EXECUTION_HANDOFF_REVIEW']['mandatory_criteria_ids'])
        r['checks']=[c for c in r['checks'] if c['criterion_id'] in handoff]
        for c in r['checks']: c['mandatory']=True
        r['planning_gates']=r['planning_gates'][:-1]
        errors=validate(r,SCHEMA)
        self.assertTrue(any('missing profile-required planning gates' in e for e in errors))

    def test_summary_counts_must_match(self):
        r=positive_report(); r['summary']['criteria_verified']=0
        self.assertTrue(any('summary.criteria_verified' in e for e in validate(r,SCHEMA)))


if __name__=='__main__': unittest.main()
