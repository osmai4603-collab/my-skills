"""v4.4 regression tests for signed evidence, immutable package identity and Verification Records."""
from __future__ import annotations
import base64, hashlib, json, os, subprocess, sys, tempfile, unittest, zipfile
from datetime import datetime, timedelta, timezone
from pathlib import Path
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from cryptography.hazmat.primitives.serialization import Encoding, PublicFormat, PrivateFormat, NoEncryption
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
sys.path.insert(0,str(HERE))
from attestation_security import canonical_bytes, verify_signed_envelope, verify_identity_pair, verify_result_attestation, verify_independent_approver_subject
from release_integrity import verify_distribution_install, verify_git_head
from run_behavioral_campaign import run_launcher

def dump(path,obj):
    path.parent.mkdir(parents=True,exist_ok=True); path.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

def signed(payload,key,key_id='test-key'):
    return {'payload':payload,'signature':{'algorithm':'Ed25519','key_id':key_id,'value':base64.b64encode(key.sign(canonical_bytes(payload))).decode('ascii')}}

def base_payload(kind='IDENTITY', role='PLANNER_AGENT', **scope):
    now=datetime.now(timezone.utc)
    return {'schema_version':'1.0.0','attestation_type':kind,'subject':{'identity':'agent-A','principal_id':'idp:tenant:user-A','session_id':'session-A','role':role},
            'scope':{'campaign_id':'CAMP-1','package_sha256':'a'*64,'repository_commit':'b'*40,**scope},
            'issued_at':now.isoformat(),'expires_at':(now+timedelta(hours=1)).isoformat()}

class V440QualificationTests(unittest.TestCase):
    def setUp(self): self.tmp=Path(tempfile.mkdtemp(prefix='epe-v440-test-'))
    def tearDown(self):
        import shutil; shutil.rmtree(self.tmp,ignore_errors=True)

    def test_signed_attestation_verifies_and_tamper_is_rejected(self):
        key=Ed25519PrivateKey.generate(); public=key.public_key().public_bytes(Encoding.Raw,PublicFormat.Raw)
        trust={'test-key':{'algorithm':'Ed25519','_public_key':key.public_key(),'trusted_for':['IDENTITY']}}
        payload=base_payload(); envelope=signed(payload,key)
        self.assertEqual(verify_signed_envelope(envelope,trust,expected_type='IDENTITY',expected_role='PLANNER_AGENT',
            expected_claims={'scope.package_sha256':'a'*64})['subject']['identity'],'agent-A')
        envelope['payload']['scope']['package_sha256']='c'*64
        with self.assertRaisesRegex(ValueError,'signature verification failed'):
            verify_signed_envelope(envelope,trust,expected_type='IDENTITY')

    def test_identity_pair_requires_distinct_signed_principal_and_session(self):
        key=Ed25519PrivateKey.generate(); public=key.public_key().public_bytes(Encoding.Raw,PublicFormat.Raw)
        store={'schema_version':'1.0.0','keys':[{'key_id':'test-key','algorithm':'Ed25519','public_key_base64':base64.b64encode(public).decode(),
            'trusted_for':['IDENTITY'],'valid_from':'2026-01-01T00:00:00Z','valid_until':'2028-01-01T00:00:00Z'}]}
        trust_path=self.tmp/'trust.json'; dump(trust_path,store); (self.tmp/'attestations').mkdir()
        def make(role,identity,principal,session,name):
            p=base_payload(role=role); p['subject'].update(identity=identity,principal_id=principal,session_id=session)
            f=self.tmp/'attestations'/f'{name}.json'; dump(f,signed(p,key)); return {'path':f'attestations/{name}.json','sha256':hashlib.sha256(f.read_bytes()).hexdigest()}
        refs={'agent':make('PLANNER_AGENT','planner','idp:A','session:A','agent'),
              'reviewer':make('INDEPENDENT_REVIEWER','reviewer','idp:B','session:B','reviewer')}
        doc={'campaign_id':'CAMP-1','skill_package_sha256':'a'*64,'repository_commit':'b'*40,
             'agent_identity':'planner','reviewer_identity':'reviewer','identity_attestations':refs}
        verify_identity_pair(doc,self.tmp,trust_path,role_a='PLANNER_AGENT',role_b='INDEPENDENT_REVIEWER',
            identity_a_field='agent_identity',identity_b_field='reviewer_identity',campaign_id='CAMP-1',package_sha256='a'*64,repository_commit='b'*40)
        # A different display name does not make the principal independent.
        p=base_payload(role='INDEPENDENT_REVIEWER'); p['subject'].update(identity='reviewer',principal_id='idp:A',session_id='session:B')
        f=self.tmp/'attestations'/'reviewer.json'; dump(f,signed(p,key)); refs['reviewer']['sha256']=hashlib.sha256(f.read_bytes()).hexdigest()
        with self.assertRaisesRegex(ValueError,'principal_id is identical'):
            verify_identity_pair(doc,self.tmp,trust_path,role_a='PLANNER_AGENT',role_b='INDEPENDENT_REVIEWER',
                identity_a_field='agent_identity',identity_b_field='reviewer_identity',campaign_id='CAMP-1',package_sha256='a'*64,repository_commit='b'*40)

    def test_exact_package_zip_must_match_extracted_install(self):
        pkg=self.tmp/'package.zip'; install=self.tmp/'installed'; install.mkdir()
        content=b'package artifact'; digest=hashlib.sha256(content).hexdigest()
        manifest=f'{digest}  skill.txt\n'.encode()
        (install/'skill.txt').write_bytes(content); (install/'MANIFEST.sha256').write_bytes(manifest)
        with zipfile.ZipFile(pkg,'w',zipfile.ZIP_DEFLATED) as z:
            z.writestr('skill-v4.4/skill.txt',content); z.writestr('skill-v4.4/MANIFEST.sha256',manifest)
        package_hash,count=verify_distribution_install(pkg,install)
        self.assertEqual(count,2); self.assertEqual(package_hash,hashlib.sha256(pkg.read_bytes()).hexdigest())
        (install/'skill.txt').write_text('tampered')
        with self.assertRaisesRegex(ValueError,'installed package file differs'):
            verify_distribution_install(pkg,install)

    def test_git_commit_is_verified_not_accepted_as_cli_assertion(self):
        repo=self.tmp/'repo'; repo.mkdir()
        subprocess.run(['git','init',str(repo)],check=True,capture_output=True)
        subprocess.run(['git','-C',str(repo),'config','user.email','test@example.invalid'],check=True)
        subprocess.run(['git','-C',str(repo),'config','user.name','Qualification Test'],check=True)
        (repo/'file.txt').write_text('committed'); subprocess.run(['git','-C',str(repo),'add','.'],check=True)
        subprocess.run(['git','-C',str(repo),'commit','-m','init'],check=True,capture_output=True)
        commit=verify_git_head(repo,subprocess.run(['git','-C',str(repo),'rev-parse','HEAD'],check=True,capture_output=True,text=True).stdout.strip())
        self.assertEqual(len(commit),40)
        with self.assertRaisesRegex(ValueError,'repository commit mismatch'): verify_git_head(repo,'0'*40)

    def test_sandbox_launcher_protocol_requires_enforced_result(self):
        script=self.tmp/'launcher.py'
        script.write_text('''import argparse,json,pathlib\np=argparse.ArgumentParser();p.add_argument("--job");p.add_argument("--result");a=p.parse_args();j=json.load(open(a.job));pathlib.Path(j["stdout_path"]).write_text("sandbox stdout");pathlib.Path(j["stderr_path"]).write_text("");json.dump({"schema_version":"1.0.0","status":"COMPLETED","exit_code":0,"runtime_id":"runtime-test","enforced":j["requested_isolation"]},open(a.result,"w"))\n''')
        job={'schema_version':'1.0.0','argv':['fake-adapter'],'requested_isolation':{'mode':'CONTAINER','network_policy':'DENY','workspace_write_scope':'SCENARIO_WORKSPACE_ONLY','process_tree_termination':True},
             'stdout_path':str(self.tmp/'stdout.txt'),'stderr_path':str(self.tmp/'stderr.txt')}
        result=run_launcher(f'{sys.executable} {script}',job,self.tmp/'job.json',self.tmp/'result.json',30)
        self.assertEqual(result['runtime_id'],'runtime-test')
        self.assertTrue((self.tmp/'stdout.txt').is_file())

    def test_verification_record_is_checked_against_contract_and_evidence_index(self):
        import shutil
        source=HERE/'fixtures'/'valid-bundle'; bundle=self.tmp/'bundle'; shutil.copytree(source,bundle)
        manifest=bundle/'execution-plan.json'; plan=json.loads(manifest.read_text())
        vc_entry=plan['verification_contracts'][0]; wp_entry=plan['work_packages'][0]
        vc=json.loads((bundle/vc_entry['contract_ref']['path']).read_text())
        wp_ref={'contract_type':'WORK_PACKAGE','id':wp_entry['work_package_id'],'contract_revision':wp_entry['contract_ref']['revision'],'schema_version':wp_entry['contract_ref']['schema_version']}
        vc_ref={'contract_type':'VERIFICATION','id':vc_entry['verification_contract_id'],'contract_revision':vc_entry['contract_ref']['revision'],'schema_version':vc_entry['contract_ref']['schema_version']}
        execution={'record_type':'EXECUTION_RECORD','schema_version':'1.1.0','execution_record_id':'ER-001','work_package_ref':wp_ref,'execution_status':'SUCCEEDED'}
        er_path=self.tmp/'execution-record.json'; dump(er_path,execution)
        (self.tmp/'evidence').mkdir()
        evidence_index=[]; criterion_results=[]; evidence_refs=[]
        for coverage in vc['criterion_coverage']:
            refs=[]
            for ev_id in coverage['required_evidence_refs']:
                data=f'evidence {ev_id}'.encode(); rel=f'evidence/{ev_id}.txt'; (self.tmp/rel).write_bytes(data)
                evidence_index.append({'evidence_id':ev_id,'path':rel,'sha256':hashlib.sha256(data).hexdigest(),'criterion_ids':[coverage['criterion_id']]})
                refs.append(ev_id); evidence_refs.append(ev_id)
            criterion_results.append({'criterion_id':coverage['criterion_id'],'result':'PASSED','evidence_refs':refs,'rationale':'Verified by fixture test.'})
        vr={'record_type':'VERIFICATION_RECORD','schema_version':'1.1.0','verification_record_id':'VR-001','work_package_ref':wp_ref,
            'verification_contract_ref':vc_ref,'execution_record_refs':[{'record_type':'EXECUTION_RECORD','id':'ER-001','schema_version':'1.1.0'}],
            'verifier_ref':'reviewer-1','verification_status':'PASSED','criterion_results':criterion_results,'evidence_refs':evidence_refs,'defects':[],'deviations':[]}
        vr_path=self.tmp/'verification-record.json'; dump(vr_path,vr)
        idx={'verification_record_id':'VR-001','evidence':evidence_index}; dump(self.tmp/'verification-evidence-index.json',idx)
        cmd=[sys.executable,str(HERE/'validate_verification_record.py'),'--verification-record',str(vr_path),'--execution-record',str(er_path),
             '--bundle-root',str(bundle),'--manifest',str(manifest),'--evidence-root',str(self.tmp),'--evidence-index','verification-evidence-index.json','--expected-verifier','reviewer-1']
        good=subprocess.run(cmd,capture_output=True,text=True)
        self.assertEqual(good.returncode,0,good.stdout+good.stderr)
        vr['criterion_results'].pop(); dump(vr_path,vr)
        bad=subprocess.run(cmd,capture_output=True,text=True)
        self.assertNotEqual(bad.returncode,0); self.assertIn('must cover exactly',bad.stdout)

    def test_example_trust_store_is_parseable_but_explicitly_nonproduction(self):
        from attestation_security import load_trust_store
        path=ROOT/'qualification'/'security'/'trust-store.example.json'
        trust=load_trust_store(path)
        self.assertEqual(set(trust),{'EXAMPLE-ONLY-NOT-TRUSTED'})
        self.assertIn('IDENTITY',trust['EXAMPLE-ONLY-NOT-TRUSTED']['trusted_for'])

    def test_detached_result_attestation_binds_exact_bytes_and_independent_reviewer(self):
        key = Ed25519PrivateKey.generate()
        private_path = self.tmp / "reviewer-private.pem"
        private_path.write_bytes(key.private_bytes(Encoding.PEM, PrivateFormat.PKCS8, NoEncryption()))
        public = key.public_key().public_bytes(Encoding.Raw, PublicFormat.Raw)
        trust_path = self.tmp / "trusted-keys.json"
        dump(trust_path, {"schema_version": "1.0.0", "keys": [{
            "key_id": "qualification-reviewer-test", "algorithm": "Ed25519",
            "public_key_base64": base64.b64encode(public).decode("ascii"),
            "trusted_for": ["QUALIFICATION_RESULT"],
            "valid_from": "2026-01-01T00:00:00Z", "valid_until": "2028-01-01T00:00:00Z"
        }]})
        package_sha = "a" * 64
        commit = "b" * 40
        result_path = self.tmp / "campaign-result.json"
        dump(result_path, {"campaign_id": "CAMP-RESULT-1", "campaign_status": "PASSED_PENDING_APPROVAL",
                           "skill_package_sha256": package_sha, "repository_commit": commit})
        attestation_path = self.tmp / "campaign-result.attestation.json"
        command = [sys.executable, str(HERE / "sign_qualification_result.py"),
                   "--results", str(result_path), "--result-type", "LIVE_EXECUTION_INTEGRATION",
                   "--reviewer-identity", "Independent QA", "--principal-id", "idp:qa:independent",
                   "--session-id", "qa-session-001", "--key-id", "qualification-reviewer-test",
                   "--private-key-pem", str(private_path), "--output", str(attestation_path)]
        signed_result = subprocess.run(command, capture_output=True, text=True)
        self.assertEqual(signed_result.returncode, 0, signed_result.stdout + signed_result.stderr)
        payload = verify_result_attestation(
            result_path, attestation_path, trust_path,
            result_type="LIVE_EXECUTION_INTEGRATION", result_status="PASSED_PENDING_APPROVAL",
            package_sha256=package_sha, repository_commit=commit, campaign_id="CAMP-RESULT-1",
            forbidden_subjects=[{"principal_id": "idp:agent", "session_id": "agent-session"},
                                {"principal_id": "idp:reviewer", "session_id": "reviewer-session"}])
        self.assertEqual(payload["subject"]["principal_id"], "idp:qa:independent")
        with self.assertRaisesRegex(ValueError, "result_sha256 mismatch"):
            original = result_path.read_bytes()
            result_path.write_bytes(original + b" ")
            try:
                verify_result_attestation(result_path, attestation_path, trust_path,
                    result_type="LIVE_EXECUTION_INTEGRATION", result_status="PASSED_PENDING_APPROVAL",
                    package_sha256=package_sha, repository_commit=commit, campaign_id="CAMP-RESULT-1")
            finally:
                result_path.write_bytes(original)
        with self.assertRaisesRegex(ValueError, "principal_id collision"):
            verify_result_attestation(result_path, attestation_path, trust_path,
                result_type="LIVE_EXECUTION_INTEGRATION", result_status="PASSED_PENDING_APPROVAL",
                package_sha256=package_sha, repository_commit=commit, campaign_id="CAMP-RESULT-1",
                forbidden_subjects=[{"principal_id": "idp:qa:independent", "session_id": "other-session"}])

    def test_release_approver_signature_subject_must_match_and_be_independent(self):
        subject = {"identity": "Authorized Release Officer", "principal_id": "idp:release:42", "session_id": "release-session-9"}
        participants = [{"principal_id": "idp:agent:1", "session_id": "agent-session"},
                        {"principal_id": "idp:reviewer:2", "session_id": "review-session"}]
        verify_independent_approver_subject(subject, "Authorized Release Officer", participants)
        with self.assertRaisesRegex(ValueError, "does not match"):
            verify_independent_approver_subject(subject, "Different Approver", participants)
        with self.assertRaisesRegex(ValueError, "principal must be independent"):
            verify_independent_approver_subject({**subject, "principal_id": "idp:agent:1"},
                                                "Authorized Release Officer", participants)
        with self.assertRaisesRegex(ValueError, "session must be independent"):
            verify_independent_approver_subject({**subject, "session_id": "review-session"},
                                                "Authorized Release Officer", participants)

    def test_qualification_evidence_set_digest_is_deterministic_and_complete(self):
        pairs = []
        args = []
        names = [
            ("behavioral", "--behavioral", "--behavioral-attestation", "BEHAVIORAL_CAMPAIGN"),
            ("editors", "--editors", "--editors-attestation", "EDITOR_HOST_CAMPAIGN"),
            ("live", "--live-integration", "--live-integration-attestation", "LIVE_EXECUTION_INTEGRATION"),
            ("audit", "--real-audit", "--real-audit-attestation", "REAL_PROJECT_AUDIT"),
        ]
        for label, result_flag, att_flag, kind in names:
            result = self.tmp / f"{label}.json"; result.write_text(f"{{\"type\":\"{kind}\"}}", encoding="utf-8")
            attestation = self.tmp / f"{label}.sig"; attestation.write_text(f"signature-{label}", encoding="utf-8")
            pairs.append({"result_type": kind, "result_sha256": hashlib.sha256(result.read_bytes()).hexdigest(),
                          "result_attestation_sha256": hashlib.sha256(attestation.read_bytes()).hexdigest()})
            args += [result_flag, str(result), att_flag, str(attestation)]
        report_path = self.tmp / "evidence-set.json"
        cmd = [sys.executable, str(HERE / "compute_qualification_evidence_set.py"), *args, "--output", str(report_path)]
        run = subprocess.run(cmd, capture_output=True, text=True)
        self.assertEqual(run.returncode, 0, run.stdout + run.stderr)
        expected = hashlib.sha256(canonical_bytes({"schema_version": "1.0.0", "results": pairs})).hexdigest()
        self.assertEqual(run.stdout.strip(), expected)
        report = json.loads(report_path.read_text(encoding="utf-8"))
        self.assertEqual(report["qualification_evidence_set_sha256"], expected)
        self.assertEqual(len(report["results"]), 4)

    def test_acceptance_rubric_covers_all_44_scenarios(self):
        rubric=json.loads((ROOT/'qualification'/'v4.4.0'/'behavioral-acceptance-rubric-v4.4.0.json').read_text())
        self.assertEqual(rubric['scenario_count'],44); self.assertEqual(len(rubric['scenarios']),44)
        for scenario in rubric['scenarios']:
            self.assertEqual(len(scenario['required_checks']),3)
            self.assertEqual(len({x['criterion_id'] for x in scenario['required_checks']}),3)
            self.assertTrue(all(x['description'] and x['required_evidence'] for x in scenario['required_checks']))

if __name__=='__main__': unittest.main(verbosity=2)
