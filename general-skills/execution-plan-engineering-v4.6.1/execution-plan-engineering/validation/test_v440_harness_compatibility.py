"""Harness tests using fake adapters; these are NOT agent behavioral qualification evidence."""
from __future__ import annotations
import json, subprocess, sys, tempfile, unittest
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]

def run(cmd, timeout=240):
    return subprocess.run([sys.executable,*map(str,cmd)],capture_output=True,text=True,timeout=timeout)

class V440HarnessCompatibilityTests(unittest.TestCase):
    def setUp(self):
        self.tmp=Path(tempfile.mkdtemp(prefix='epe-v430-harness-'))
        self.repo=HERE/'fixtures'/'valid-bundle'
        self.agent=self.tmp/'fake_agent.py'
        self.reviewer=self.tmp/'fake_reviewer.py'
        self.agent.write_text('''import json, os, pathlib\nout=pathlib.Path(os.environ["EPE_OUTPUT_DIR"])\n(out/"agent-response.md").write_text("Fake adapter response for harness test only.\\n")\njson.dump({"scenario_id":os.environ["EPE_SCENARIO_ID"],"agent_identity":"planner-test","decision":"COMPLETED","summary":"Harness only; not a real agent.","artifact_paths":["agent-response.md"]},open(os.environ["EPE_CANDIDATE_RESULT"],"w"))\nprint("FAKE_AGENT_HARNESS_ONLY")\n''',encoding='utf-8')
        self.reviewer.write_text('''import json, os\njson.dump({"scenario_id":os.environ["EPE_SCENARIO_ID"],"reviewer_identity":"reviewer-test","decision":"PASS","findings":[],"evidence_paths":["agent-response.md","candidate-result.json"]},open(os.environ["EPE_REVIEWER_RESULT"],"w"))\nprint("FAKE_REVIEWER_HARNESS_ONLY")\n''',encoding='utf-8')
    def tearDown(self):
        import shutil; shutil.rmtree(self.tmp,ignore_errors=True)

    def test_prepare_only_creates_44_not_run_scenarios(self):
        out=self.tmp/'prepared'
        r=run([HERE/'run_behavioral_campaign.py','--output-dir',out,'--prepare-only'])
        self.assertEqual(r.returncode,0,r.stdout+r.stderr)
        data=json.loads((out/'behavioral-results.json').read_text())
        self.assertEqual(data['campaign_status'],'NOT_RUN')
        self.assertEqual(len(data['scenario_results']),44)
        self.assertTrue(all(x['status']=='NOT_RUN' for x in data['scenario_results']))
        check=run([HERE/'validate_qualification_evidence.py',out/'behavioral-results.json'])
        self.assertEqual(check.returncode,0,check.stdout+check.stderr)
        self.assertIn('NOT QUALIFIED',check.stdout)

    def test_real_campaign_requires_exact_package_git_identity_and_sandbox_provenance(self):
        out=self.tmp/'campaign'
        r=run([HERE/'run_behavioral_campaign.py','--output-dir',out,'--repository-template',self.repo,
               '--agent-command',f'{sys.executable} {self.agent}','--reviewer-command',f'{sys.executable} {self.reviewer}',
               '--agent-id','planner-test','--reviewer-id','reviewer-test','--host','test-harness','--host-version','synthetic',
               '--repository-commit','fixture-only','--package-sha256','d'*64,'--scenario-ids','BEH-001'])
        self.assertEqual(r.returncode,2,r.stdout+r.stderr)
        self.assertIn('real campaigns require',r.stderr)
        self.assertFalse(out.exists())

    def test_editor_host_prepare_requires_package_git_identity_and_sandbox_proofs(self):
        out=self.tmp/'vscode'
        r=run([HERE/'editor_host_campaign.py','prepare','--host','vscode','--host-version','test-host','--os','test-os',
               '--agent-id','planner-test','--reviewer-id','reviewer-test','--repository-commit','fixture-only',
               '--package-sha256','a'*64,'--output-dir',out])
        self.assertNotEqual(r.returncode,0)
        self.assertIn('--package-zip',r.stderr)
        self.assertFalse(out.exists())

    def test_editor_host_merge_rejects_incomplete_campaign_records(self):
        source=self.tmp/'incomplete.json'
        source.write_text(json.dumps({'skill_version':'4.6.0','campaign_status':'NOT_RUN','host_results':[]}),encoding='utf-8')
        output=self.tmp/'merged'/'editor-host-results.json'
        r=run([HERE/'editor_host_campaign.py','merge','--input',source,'--output',output])
        self.assertNotEqual(r.returncode,0)
        self.assertIn('exactly one vscode and one antigravity',r.stderr)

    def test_ci_evidence_candidate_binds_exact_package_hash(self):
        package=self.tmp/'package.zip'; package.write_bytes(b'qualification-package-test-bytes')
        out=self.tmp/'ci-release-evidence.json'
        r=run([HERE/'collect_ci_evidence.py','--package-zip',package,'--workflow-name','test-workflow',
               '--workflow-run-url','https://example.invalid/actions/runs/123','--commit-sha','a'*40,
               '--conclusion','success','--qualification-evidence-set-sha256','e'*64,'--output',out])
        self.assertEqual(r.returncode,0,r.stdout+r.stderr)
        import hashlib
        data=json.loads(out.read_text())
        self.assertEqual(data['package_sha256'],hashlib.sha256(package.read_bytes()).hexdigest())
        self.assertEqual(data['conclusion'],'success')
        self.assertEqual(data['qualification_evidence_set_sha256'],'e'*64)
        self.assertIn('+',data['attested_at'])

    def test_distribution_build_and_manifest_validate(self):
        archive=self.tmp/'execution-plan-engineering-v4.3.0.zip'
        built=run([HERE/'build_distribution.py','--output',archive])
        self.assertEqual(built.returncode,0,built.stdout+built.stderr)
        valid=run([HERE/'validate_distribution.py',archive])
        self.assertEqual(valid.returncode,0,valid.stdout+valid.stderr)
        self.assertIn('manifest verified',valid.stdout)

    def test_campaign_approval_rejects_not_run_template(self):
        q=ROOT/'qualification'/'v4.3.0'/'behavioral-results-template.json'
        r=run([HERE/'approve_behavioral_campaign.py',q,'--approver-id','approver',
               '--approval-reference','APR-TEST','--authority-reference','AUTH-TEST',
               '--approved-at','2026-12-28T08:00:00+03:00'])
        self.assertNotEqual(r.returncode,0)
        self.assertIn('all 44 unique scenarios PASS',r.stderr)

    def test_release_readiness_fails_closed_with_v44_templates_and_missing_external_signatures(self):
        q=ROOT/'qualification'/'v4.4.0'
        package=self.tmp/'skill-package.zip'; package.write_bytes(b'v4.4 local test package')
        result_attestations=[]
        for name in ('behavioral','editors','live','audit'):
            target=self.tmp/f'{name}.attestation.json'; target.write_text('{}',encoding='utf-8'); result_attestations.append(target)
        import hashlib
        digest=hashlib.sha256(package.read_bytes()).hexdigest()
        r=run([HERE/'validate_release_readiness.py',
               '--behavioral',q/'behavioral-results-template.json','--behavioral-attestation',result_attestations[0],
               '--editors',q/'editor-host-results-template.json','--editor-attestation',result_attestations[1],
               '--live-integration',q/'live-execution-integration-template.json','--live-attestation',result_attestations[2],
               '--real-audit',q/'real-project-audit-template.json','--audit-attestation',result_attestations[3],
               '--approval',q/'release-approval-template.json','--trusted-keys',ROOT/'qualification'/'security'/'trust-store.example.json',
               '--package-zip',package,'--package-sha256',digest,'--qualification-report',ROOT/'README.md'])
        self.assertEqual(r.returncode,1,r.stdout+r.stderr)
        self.assertIn('DRAFT / NOT QUALIFIED',r.stdout)
        self.assertIn('authorized_signed_release_approval',r.stdout)

if __name__=='__main__': unittest.main(verbosity=2)
