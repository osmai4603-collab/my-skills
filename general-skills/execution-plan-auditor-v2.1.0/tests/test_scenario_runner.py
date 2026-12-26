from __future__ import annotations
import contextlib, io, json, subprocess, sys, tempfile, unittest
from unittest.mock import patch
from pathlib import Path
from jsonschema import Draft202012Validator
from evaluation.run_scenario import resolve_record_path, calculate_unique_coverage, missing_scenarios_by_host, validate_release_approval, required_gold_state_ids, main

ROOT = Path(__file__).resolve().parents[1]


class ScenarioRunnerTests(unittest.TestCase):
    def test_record_paths_reject_parent_traversal_and_windows_separators(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td).resolve()
            for value in ('../outside.txt', 'nested/../../outside.txt', 'nested\\outside.txt', '/etc/passwd'):
                path, error = resolve_record_path(root, value, 'fixture')
                self.assertIsNone(path, value)
                self.assertIsNotNone(error, value)

    def test_record_paths_reject_symlink_escape(self):
        with tempfile.TemporaryDirectory() as td, tempfile.TemporaryDirectory() as outside:
            root = Path(td).resolve(); outside = Path(outside).resolve()
            (outside/'secret.txt').write_text('secret', encoding='utf-8')
            (root/'linked.txt').symlink_to(outside/'secret.txt')
            path, error = resolve_record_path(root, 'linked.txt', 'evidence')
            self.assertIsNone(path)
            self.assertIn('escapes', error)

    def test_result_schema_requires_provenance_gold_and_review_attestation(self):
        schema = json.loads((ROOT/'evaluation/scenario-result.schema.json').read_text(encoding='utf-8'))
        Draft202012Validator.check_schema(schema)
        required = set(schema['required'])
        self.assertTrue({'scenario_brief_sha256','gold_standard_sha256','gold_standard_case_sha256','planner_agent_identity','source_snapshot_path','source_snapshot_sha256','raw_response_sha256','report_sha256','review_attestation_path','review_attestation_sha256','qualification_run','gold_standard_sha256'}.issubset(required))

    def test_change_impact_gold_state_scope_includes_dynamic_affected_criteria(self):
        policy = json.loads((ROOT/'profiles/profile-policy.json').read_text(encoding='utf-8'))
        base = set(policy['profiles']['PLAN_CHANGE_IMPACT']['mandatory_criteria_ids'])
        case = {'required_profile':'PLAN_CHANGE_IMPACT','affected_criterion_ids':['EPA-053']}
        spec = {'required_check_criteria':['EPA-053','EPA-074']}
        required, errors = required_gold_state_ids(case, spec)
        self.assertEqual(required, base | {'EPA-053'})
        self.assertEqual(errors, [])
        missing, errors = required_gold_state_ids({'required_profile':'PLAN_CHANGE_IMPACT','affected_criterion_ids':[]}, spec)
        self.assertIn('EPA-053', errors[0])
        self.assertNotIn('EPA-053', missing)
        _, errors = required_gold_state_ids({'required_profile':'UNKNOWN_PROFILE','affected_criterion_ids':[]}, spec)
        self.assertIn('unknown required_profile', errors[0])
        _, errors = required_gold_state_ids({'required_profile':'PLAN_CHANGE_IMPACT','affected_criterion_ids':None}, spec)
        self.assertIn('must be an array', errors[0])

    def test_unique_scenario_coverage_does_not_count_duplicate_records(self):
        rows = [
            {'scenario_id':'EPA-S01','host':'VS Code','profile':'FULL_PLAN_AUDIT','scenario_class':'POSITIVE_CONTROL'},
            {'scenario_id':'EPA-S01','host':'VS Code','profile':'FULL_PLAN_AUDIT','scenario_class':'POSITIVE_CONTROL'},
            {'scenario_id':'EPA-S02','host':'VS Code','profile':'FULL_PLAN_AUDIT','scenario_class':'STRUCTURAL_OR_EVIDENCE'},
            {'scenario_id':'EPA-S03','host':'Antigravity','profile':'FULL_PLAN_AUDIT','scenario_class':'STRUCTURAL_OR_EVIDENCE'},
        ]
        coverage = calculate_unique_coverage(rows)
        self.assertEqual(len(coverage['hosts']['VS Code']['scenarios']), 2)
        self.assertEqual(len(coverage['hosts']['Antigravity']['scenarios']), 1)
        self.assertEqual(len(coverage['profiles']['FULL_PLAN_AUDIT']), 3)

    def test_runner_direct_cli_invocation_works_from_outside_package(self):
        with tempfile.TemporaryDirectory() as td:
            result = subprocess.run([sys.executable, str(ROOT/'evaluation/run_scenario.py'), '--help'], cwd=td, capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn('--gold-standard', result.stdout)
            self.assertIn('--release-approval', result.stdout)

    def test_one_scenario_on_both_hosts_is_valid_coverage_not_a_duplicate(self):
        rows = [
            {'scenario_id':'EPA-S08','host':'VS Code','profile':'FULL_PLAN_AUDIT','scenario_class':'SEMANTIC_OR_OPERATIONAL'},
            {'scenario_id':'EPA-S08','host':'Antigravity','profile':'FULL_PLAN_AUDIT','scenario_class':'SEMANTIC_OR_OPERATIONAL'},
        ]
        coverage = calculate_unique_coverage(rows)
        self.assertEqual(len(coverage['hosts']['VS Code']['scenarios']), 1)
        self.assertEqual(len(coverage['hosts']['Antigravity']['scenarios']), 1)
        self.assertEqual(len(coverage['profiles']['FULL_PLAN_AUDIT']), 1)

    def test_release_approval_is_bound_to_campaign_and_independent_approver(self):
        approval = {
            'schema_version':'1.0.0', 'artifact_type':'EPA-QUALIFICATION-RELEASE-APPROVAL/1.0.0',
            'package_version':'2.1.0', 'campaign_evidence_sha256':'a'*64,
            'supported_hosts':['Antigravity','VS Code'], 'release_approver_identity':'release-owner',
            'release_approver_role':'RELEASE_APPROVER', 'approved_at':'2026-12-27T00:00:00Z',
            'authority_reference':'GOV-APPROVAL-001', 'decision':'APPROVE_QUALIFICATION',
            'approval_attestation':'The authorized release approver reviewed the exact campaign evidence digest, all gold cases, all host and Profile coverage, metrics, zero-tolerance controls, diagnostics and package release scope before granting this approval.'
        }
        self.assertEqual(validate_release_approval(approval, 'a'*64, [], {}, ['Antigravity','VS Code']), [])
        errors = validate_release_approval(approval, 'b'*64, [], {}, ['Antigravity','VS Code'])
        self.assertTrue(any('campaign_evidence_sha256' in error for error in errors))
        qualifying = [{'record':{'agent_identity':'release-owner','planner_agent_identity':'planner','reviewer':'reviewer'}}]
        errors = validate_release_approval(approval, 'a'*64, qualifying, {}, ['Antigravity','VS Code'])
        self.assertTrue(any('independent' in error for error in errors))

    def test_unapproved_gold_standard_fails_closed_without_metrics(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td); results = root/'results'; out = root/'summary'; results.mkdir()
            with contextlib.redirect_stdout(io.StringIO()):
                with patch('sys.argv', ['run_scenario.py', '--results-dir', str(results), '--output-dir', str(out)]):
                    rc = main()
            self.assertEqual(rc, 1)
            summary = json.loads((out/'campaign-summary.json').read_text(encoding='utf-8'))
            self.assertEqual(summary['qualification_status'], 'NOT_QUALIFIED')
            self.assertIsNone(summary['metrics'])
            self.assertIn('gold standard status is not APPROVED_FOR_CAMPAIGN', '\n'.join(summary['diagnostics']))

    def test_each_supported_host_must_cover_every_required_scenario(self):
        required = {'EPA-S01','EPA-S02','EPA-S03'}
        actual = {'VS Code': {'EPA-S01','EPA-S02','EPA-S03'}, 'Antigravity': {'EPA-S01','EPA-S02'}}
        missing = missing_scenarios_by_host(actual, required)
        self.assertEqual(missing['VS Code'], [])
        self.assertEqual(missing['Antigravity'], ['EPA-S03'])


if __name__ == '__main__':
    unittest.main()
