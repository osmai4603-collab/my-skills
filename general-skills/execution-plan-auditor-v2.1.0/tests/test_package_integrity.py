from __future__ import annotations
import json, re, unittest, subprocess, sys, tempfile, zipfile
from pathlib import Path
from tools.verify_manifest import verify as verify_manifest

ROOT = Path(__file__).resolve().parents[1]


class PackageIntegrityTests(unittest.TestCase):
    def test_required_package_files_exist(self):
        required = [
            'SKILL.md','README.md','README-AR.md','ROLE.yaml','VERSION','CHANGELOG.md',
            'references/criteria-catalog.md','references/criteria-catalog.json',
            'references/reference-loading-policy.md','references/gate-criteria-map.json',
            'profiles/profile-registry.yaml','profiles/profile-policy.json',
            'contracts/plan-audit-report.schema.json','security/threat-and-permission-model.md',
            'validation/validate_audit_report.py','tools/verify_manifest.py','tools/build_runtime_package.py',
            'examples/sample-audit-report.json','evaluation/evaluation-plan.md','evaluation/acceptance-scenarios.md',
            'evaluation/scenario-matrix.json','evaluation/scenario-result.schema.json','evaluation/run_scenario.py',
            'evaluation/qualification_metrics.py','evaluation/qualification-policy.json',
            'evaluation/gold-standard.json','evaluation/gold-standard.schema.json',
            'evaluation/gold-adjudication.schema.json','evaluation/gold-adjudication.template.json',
            'evaluation/release-approval.schema.json','evaluation/release-approval.template.json',
            'evaluation/review-attestation.schema.json','evaluation/review-attestation.template.json',
            'evaluation/result-record.template.json','evaluation/release-approval.schema.json','evaluation/release-approval.template.json',
            'evaluation/snapshot_readonly.py','evaluation/fixtures/index.json','evaluation/fixtures/README.md',
            'deployment/runtime-files.txt','deployment/README-AR.md','docs/RELEASE-IMPLEMENTATION-REPORT-AR.md'
        ]
        for path in required:
            with self.subTest(path=path):
                self.assertTrue((ROOT / path).is_file())

    def test_criteria_catalog_has_75_unique_ids_and_mandatory_metadata(self):
        catalog = json.loads((ROOT/'references/criteria-catalog.json').read_text(encoding='utf-8'))
        ids = [item['criterion_id'] for item in catalog['criteria']]
        self.assertEqual(len(ids), 75)
        self.assertEqual(len(ids), len(set(ids)))
        fields = {'criterion_id','name','description','requirement_type','requirement','applicability','verification_method','evidence_requirements','expected_outcome','impact_or_severity_guidance','source_references','limitations','owner_skill','criterion_version','profile_constraints','change_policy','mandatory_profiles','applicability_decision_rule'}
        for item in catalog['criteria']:
            self.assertTrue(fields.issubset(item.keys()))
        markdown = (ROOT/'references/criteria-catalog.md').read_text(encoding='utf-8')
        self.assertEqual(ids, re.findall(r'^\| (EPA-\d{3}) \|', markdown, re.M))

    def test_profile_policy_mandatory_set_matches_catalog(self):
        catalog = json.loads((ROOT/'references/criteria-catalog.json').read_text(encoding='utf-8'))
        policy = json.loads((ROOT/'profiles/profile-policy.json').read_text(encoding='utf-8'))
        for item in catalog['criteria']:
            expected = {pid for pid, profile in policy['profiles'].items() if item['criterion_id'] in profile['mandatory_criteria_ids']}
            self.assertEqual(set(item['mandatory_profiles']), expected, item['criterion_id'])
        self.assertEqual(len(policy['profiles']['FULL_PLAN_AUDIT']['mandatory_criteria_ids']), 75)
        self.assertEqual(len(policy['profiles']['DRAFT_PLAN_REVIEW']['mandatory_criteria_ids']), 75)
        self.assertEqual(set(policy['profiles']['FULL_PLAN_AUDIT']['required_gates']), {f'PG{i}' for i in range(9)})
        self.assertEqual(set(policy['profiles']['EXECUTION_HANDOFF_REVIEW']['required_gates']), {f'PG{i}' for i in range(9)})

    def test_gate_map_covers_exactly_pg0_to_pg8_and_known_criteria(self):
        catalog = json.loads((ROOT/'references/criteria-catalog.json').read_text(encoding='utf-8'))
        gate_map = json.loads((ROOT/'references/gate-criteria-map.json').read_text(encoding='utf-8'))
        self.assertEqual(set(gate_map['gates']), {f'PG{i}' for i in range(9)})
        known = {item['criterion_id'] for item in catalog['criteria']}
        for gate, ids in gate_map['gates'].items():
            self.assertTrue(ids, gate)
            self.assertTrue(set(ids).issubset(known), gate)

    def test_acceptance_scenarios_cover_70_unique_cases_and_all_profiles(self):
        text = (ROOT/'evaluation/acceptance-scenarios.md').read_text(encoding='utf-8')
        ids = re.findall(r'^\| (EPA-S\d{2}) \|', text, re.M)
        matrix = json.loads((ROOT/'evaluation/scenario-matrix.json').read_text(encoding='utf-8'))
        self.assertEqual(len(ids), 70)
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual(set(ids), {item['scenario_id'] for item in matrix['scenarios']})
        for item in matrix['scenarios']:
            self.assertTrue((ROOT/item['fixture_ref']).is_file(), item['scenario_id'])
            self.assertIn(item['required_profile'], matrix_profiles())
        from collections import Counter
        counts = Counter(item['required_profile'] for item in matrix['scenarios'])
        self.assertEqual(counts, {'FULL_PLAN_AUDIT': 56, 'DRAFT_PLAN_REVIEW': 4, 'PLAN_CHANGE_IMPACT': 5, 'EXECUTION_HANDOFF_REVIEW': 5})
        positives = [item for item in matrix['scenarios'] if item['scenario_class'] == 'POSITIVE_CONTROL']
        self.assertGreaterEqual(len(positives), 3)
        self.assertTrue({'EPA-S69', 'EPA-S70'}.issubset({item['scenario_id'] for item in positives}))


    def test_every_scenario_is_required_on_each_supported_host(self):
        policy = json.loads((ROOT/'evaluation/qualification-policy.json').read_text(encoding='utf-8'))
        matrix = json.loads((ROOT/'evaluation/scenario-matrix.json').read_text(encoding='utf-8'))
        self.assertTrue(policy['require_every_scenario_each_host'])
        self.assertEqual(policy['minimum_unique_scenarios_per_host'], len(matrix['scenarios']))
        self.assertEqual(set(policy['allowed_hosts']), {'VS Code', 'Antigravity'})

    def test_every_positive_control_gold_case_is_a_no_finding_control(self):
        matrix = json.loads((ROOT/'evaluation/scenario-matrix.json').read_text(encoding='utf-8'))
        gold = json.loads((ROOT/'evaluation/gold-standard.json').read_text(encoding='utf-8'))
        positive_ids = {item['scenario_id'] for item in matrix['scenarios'] if item['scenario_class'] == 'POSITIVE_CONTROL'}
        gold_by_id = {case['scenario_id']: case for case in gold['cases']}
        self.assertGreaterEqual(len(positive_ids), 3)
        for scenario_id in positive_ids:
            with self.subTest(scenario_id=scenario_id):
                self.assertEqual(gold_by_id[scenario_id]['expected_findings'], [])

    def test_gold_standard_is_pending_and_not_a_qualification_oracle_yet(self):
        gold = json.loads((ROOT/'evaluation/gold-standard.json').read_text(encoding='utf-8'))
        self.assertEqual(gold['status'], 'DRAFT_PENDING_INDEPENDENT_ADJUDICATION')
        self.assertEqual(gold['case_count'], 70)
        self.assertEqual(len(gold['cases']), 70)
        self.assertTrue(all(case['adjudication_status'] == 'PENDING_ADJUDICATION' for case in gold['cases']))
        self.assertTrue(all(case['fixture_tree_sha256'] is None for case in gold['cases']))
        profile_policy = json.loads((ROOT/'profiles/profile-policy.json').read_text(encoding='utf-8'))['profiles']
        scenario_matrix = json.loads((ROOT/'evaluation/scenario-matrix.json').read_text(encoding='utf-8'))
        scenario_by_id = {item['scenario_id']: item for item in scenario_matrix['scenarios']}
        for case in gold['cases']:
            expected_ids = set(profile_policy[case['required_profile']]['mandatory_criteria_ids']) | set(case['affected_criterion_ids'])
            state_ids = [item['criterion_id'] for item in case['expected_criterion_states']]
            self.assertTrue(set(scenario_by_id[case['scenario_id']].get('required_check_criteria', [])).issubset(expected_ids), case['scenario_id'])
            self.assertEqual(set(state_ids), expected_ids, case['scenario_id'])
            self.assertEqual(len(state_ids), len(set(state_ids)), case['scenario_id'])
            if case['required_profile'] != 'PLAN_CHANGE_IMPACT':
                self.assertEqual(case['affected_criterion_ids'], [], case['scenario_id'])
            self.assertTrue(all(item['verification_status'] == 'PENDING_ADJUDICATION' for item in case['expected_criterion_states']))

    def test_qualification_templates_validate_against_their_contracts(self):
        from jsonschema import Draft202012Validator, FormatChecker
        pairs = [
            ('evaluation/gold-standard.json', 'evaluation/gold-standard.schema.json'),
            ('evaluation/gold-adjudication.template.json', 'evaluation/gold-adjudication.schema.json'),
            ('evaluation/review-attestation.template.json', 'evaluation/review-attestation.schema.json'),
            ('evaluation/release-approval.template.json', 'evaluation/release-approval.schema.json'),
            ('evaluation/result-record.template.json', 'evaluation/scenario-result.schema.json'),
            ('examples/sample-audit-report.json', 'contracts/plan-audit-report.schema.json'),
        ]
        for data_path, schema_path in pairs:
            with self.subTest(template=data_path):
                data = json.loads((ROOT / data_path).read_text(encoding='utf-8'))
                schema = json.loads((ROOT / schema_path).read_text(encoding='utf-8'))
                Draft202012Validator.check_schema(schema)
                errors = list(Draft202012Validator(schema, format_checker=FormatChecker()).iter_errors(data))
                self.assertEqual(errors, [], [error.message for error in errors])

    def test_independent_review_requires_full_criterion_and_evidence_review(self):
        schema = json.loads((ROOT/'evaluation/review-attestation.schema.json').read_text(encoding='utf-8'))
        required = set(schema['required'])
        controls = {
            'all_required_criterion_states_reviewed',
            'all_applicability_decisions_reviewed',
            'verified_evidence_support_reviewed',
            'finding_severity_and_blocking_reviewed',
        }
        self.assertTrue(controls.issubset(required))
        for name in controls:
            self.assertIs(schema['properties'][name]['const'], True)

    def test_runtime_zip_builder_excludes_evaluator_only_files(self):
        with tempfile.TemporaryDirectory() as td:
            output = Path(td) / 'runtime.zip'
            result = subprocess.run([sys.executable, str(ROOT/'tools/build_runtime_package.py'), '--output', str(output)], cwd=td, capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            with zipfile.ZipFile(output) as archive:
                names = archive.namelist()
                self.assertTrue(any(name.endswith('/SKILL.md') for name in names))
                self.assertTrue(any(name.endswith('/RUNTIME-README.md') for name in names))
                self.assertFalse(any('/evaluation/' in name or '/tests/' in name or '/docs/' in name for name in names))
                self.assertFalse(any('gold-standard' in name or 'scenario-matrix' in name for name in names))

    def test_runtime_allowlist_excludes_evaluator_assets(self):
        entries = [line.strip() for line in (ROOT/'deployment/runtime-files.txt').read_text().splitlines() if line.strip()]
        self.assertIn('SKILL.md', entries)
        self.assertNotIn('evaluation/', entries)
        self.assertNotIn('tests/', entries)
        for entry in entries:
            path = ROOT / entry
            self.assertTrue(path.exists(), entry)

    def test_markdown_relative_links_resolve(self):
        for md in ROOT.rglob('*.md'):
            for target in re.findall(r'\[[^\]]+\]\(([^)]+)\)', md.read_text(encoding='utf-8')):
                if '://' in target or target.startswith(('#', 'mailto:')):
                    continue
                resolved = (md.parent / target.split('#', 1)[0]).resolve()
                with self.subTest(source=str(md.relative_to(ROOT)), target=target):
                    self.assertTrue(resolved.exists())

    def test_role_and_skill_versions_match(self):
        role = (ROOT/'ROLE.yaml').read_text(encoding='utf-8')
        skill = (ROOT/'SKILL.md').read_text(encoding='utf-8')
        self.assertIn('version: 2.1.0', role)
        self.assertIn('version: "2.1.0"', skill)
        self.assertEqual((ROOT/'VERSION').read_text().strip(), '2.1.0')
        self.assertIn('name: execution-plan-auditor', skill)
        self.assertIn('risk_assessment_matrix: 1.0.0', role)

    def test_report_contract_remains_2_0_0_and_non_authorizing(self):
        schema = json.loads((ROOT/'contracts/plan-audit-report.schema.json').read_text(encoding='utf-8'))
        self.assertEqual(schema['properties']['schema_version']['const'], '2.0.0')
        report = json.loads((ROOT/'examples/sample-audit-report.json').read_text(encoding='utf-8'))
        self.assertEqual(report['schema_version'], '2.0.0')
        self.assertIs(report['execution_authorization'], False)

    def test_manifest_covers_all_package_files_and_hashes_match(self):
        self.assertEqual(verify_manifest(ROOT), [])


def matrix_profiles():
    policy = json.loads((ROOT/'profiles/profile-policy.json').read_text(encoding='utf-8'))
    return set(policy['profiles'])


if __name__ == '__main__':
    unittest.main()
