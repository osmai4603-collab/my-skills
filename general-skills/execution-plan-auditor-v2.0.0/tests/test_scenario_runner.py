from __future__ import annotations
import json, tempfile, unittest, hashlib, contextlib, io
from unittest.mock import patch
from pathlib import Path
from jsonschema import Draft202012Validator
from evaluation.run_scenario import resolve_record_path, tree_sha_from_entries, main
from evaluation.snapshot_readonly import inventory, tree_sha256

ROOT=Path(__file__).resolve().parents[1]

class ScenarioRunnerTests(unittest.TestCase):
    def test_record_paths_reject_parent_traversal_and_windows_separators(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td).resolve()
            for value in ('../outside.txt','nested/../../outside.txt','nested\\outside.txt','/etc/passwd'):
                path,error=resolve_record_path(root,value,'fixture')
                self.assertIsNone(path,value)
                self.assertIsNotNone(error,value)

    def test_record_paths_reject_symlink_escape(self):
        with tempfile.TemporaryDirectory() as td, tempfile.TemporaryDirectory() as outside:
            root=Path(td).resolve(); outside=Path(outside).resolve()
            (outside/'secret.txt').write_text('secret',encoding='utf-8')
            (root/'linked.txt').symlink_to(outside/'secret.txt')
            path,error=resolve_record_path(root,'linked.txt','evidence')
            self.assertIsNone(path)
            self.assertIn('symlink',error)

    def test_tree_fingerprint_is_order_independent(self):
        a={'a.txt':{'type':'file','sha256':'a','size':1},'b.txt':{'type':'file','sha256':'b','size':1}}
        b={'b.txt':{'type':'file','sha256':'b','size':1},'a.txt':{'type':'file','sha256':'a','size':1}}
        self.assertEqual(tree_sha_from_entries(a),tree_sha_from_entries(b))

    def test_result_schema_requires_provenance_and_preservation_fields(self):
        schema=json.loads((ROOT/'evaluation/scenario-result.schema.json').read_text(encoding='utf-8'))
        Draft202012Validator.check_schema(schema)
        required=set(schema['required'])
        self.assertTrue({'scenario_brief_sha256','planner_agent_identity','source_snapshot_path','source_snapshot_sha256'}.issubset(required))


    def test_runner_verifies_snapshot_brief_and_report_identity_before_campaign_coverage(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td); results=root/'results'; out=root/'summary'; results.mkdir()
            fixture=results/'fixtures'/'EPA-S02'/'plan-root'; fixture.mkdir(parents=True)
            (fixture/'note.txt').write_text('immutable test fixture',encoding='utf-8')
            entries=inventory(fixture)
            snapshot={'snapshot_version':'1.0.0','root_name':fixture.name,'tree_sha256':tree_sha256(entries),'entries':entries}
            snap=results/'snapshots'/'EPA-S02-before.json'; snap.parent.mkdir(parents=True)
            snap.write_text(json.dumps(snapshot,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
            raw=results/'raw'/'EPA-S02.txt'; raw.parent.mkdir(parents=True); raw.write_text('synthetic agent response',encoding='utf-8')
            report=json.loads((ROOT/'examples/sample-audit-report.json').read_text(encoding='utf-8'))
            report['audit_context'].update({'agent_identity':'Auditor Agent','host':'VS Code','host_version':'1.99','execution_mode':'AGENT_RUN','independent_review':True})
            rpt=results/'reports'/'EPA-S02'/'audit-report.json'; rpt.parent.mkdir(parents=True); rpt.write_text(json.dumps(report),encoding='utf-8')
            matrix=json.loads((ROOT/'evaluation/scenario-matrix.json').read_text(encoding='utf-8'))
            spec=next(x for x in matrix['scenarios'] if x['scenario_id']=='EPA-S02')
            brief=ROOT/spec['fixture_ref']
            record={
              'scenario_id':'EPA-S02','fixture_path':'fixtures/EPA-S02/plan-root',
              'fixture_sha256':tree_sha256(entries),'scenario_brief_sha256':hashlib.sha256(brief.read_bytes()).hexdigest(),
              'run_id':'RUN-TEST-001','executed_at':'2026-12-27T10:00:00Z','agent_identity':'Auditor Agent',
              'planner_agent_identity':'Planner Agent','host':'VS Code','host_version':'1.99','execution_mode':'AGENT_RUN',
              'raw_response_path':'raw/EPA-S02.txt','report_path':'reports/EPA-S02/audit-report.json',
              'source_snapshot_path':'snapshots/EPA-S02-before.json','source_snapshot_sha256':hashlib.sha256(snap.read_bytes()).hexdigest(),
              'reviewer':'Independent QA Reviewer','independent_review':True,'notes':[]}
            (results/'EPA-S02__VSCode__RUN-TEST-001.json').write_text(json.dumps(record),encoding='utf-8')
            with patch('sys.argv',['run_scenario.py','--results-dir',str(results),'--output-dir',str(out)]), contextlib.redirect_stdout(io.StringIO()):
                rc=main()
            self.assertEqual(rc,1)  # 55 scenarios are intentionally absent and S02 report is not the expected verdict.
            summary=json.loads((out/'campaign-summary.json').read_text(encoding='utf-8'))
            diagnostics='\n'.join(summary['diagnostics'])
            self.assertNotIn('scenario brief SHA-256 does not match',diagnostics)
            self.assertNotIn('source snapshot SHA-256 mismatch',diagnostics)
            self.assertNotIn('source fixture changed during audit',diagnostics)

    def test_runner_detects_source_tree_modified_after_snapshot(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td); results=root/'results'; out=root/'summary'; results.mkdir()
            fixture=results/'fixtures'/'EPA-S02'/'plan-root'; fixture.mkdir(parents=True)
            source=fixture/'input.txt'; source.write_text('before',encoding='utf-8')
            entries=inventory(fixture)
            snap=results/'snapshot.json'; snap.write_text(json.dumps({'snapshot_version':'1.0.0','root_name':fixture.name,'tree_sha256':tree_sha256(entries),'entries':entries}),encoding='utf-8')
            source.write_text('after',encoding='utf-8')
            raw=results/'raw.txt'; raw.write_text('response',encoding='utf-8')
            report=json.loads((ROOT/'examples/sample-audit-report.json').read_text(encoding='utf-8'))
            report['audit_context'].update({'agent_identity':'Auditor Agent','host':'VS Code','host_version':'1.99','execution_mode':'AGENT_RUN','independent_review':True})
            rpt=results/'report.json'; rpt.write_text(json.dumps(report),encoding='utf-8')
            matrix=json.loads((ROOT/'evaluation/scenario-matrix.json').read_text(encoding='utf-8'))
            spec=next(x for x in matrix['scenarios'] if x['scenario_id']=='EPA-S02'); brief=ROOT/spec['fixture_ref']
            record={'scenario_id':'EPA-S02','fixture_path':'fixtures/EPA-S02/plan-root','fixture_sha256':tree_sha256(entries),
              'scenario_brief_sha256':hashlib.sha256(brief.read_bytes()).hexdigest(),'run_id':'RUN-TEST-002','executed_at':'2026-12-27T10:00:00Z',
              'agent_identity':'Auditor Agent','planner_agent_identity':'Planner Agent','host':'VS Code','host_version':'1.99','execution_mode':'AGENT_RUN',
              'raw_response_path':'raw.txt','report_path':'report.json','source_snapshot_path':'snapshot.json',
              'source_snapshot_sha256':hashlib.sha256(snap.read_bytes()).hexdigest(),'reviewer':'Independent Reviewer','independent_review':True,'notes':[]}
            (results/'record.json').write_text(json.dumps(record),encoding='utf-8')
            with patch('sys.argv',['run_scenario.py','--results-dir',str(results),'--output-dir',str(out)]), contextlib.redirect_stdout(io.StringIO()):
                rc=main()
            self.assertEqual(rc,1)
            summary=json.loads((out/'campaign-summary.json').read_text(encoding='utf-8'))
            self.assertTrue(any('source fixture changed during audit' in x for x in summary['diagnostics']))
if __name__=='__main__': unittest.main()
