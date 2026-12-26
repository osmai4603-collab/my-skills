from __future__ import annotations
import json, re, unittest
from tools.verify_manifest import verify as verify_manifest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]

class PackageIntegrityTests(unittest.TestCase):
    def test_required_package_files_exist(self):
        required=[
          'SKILL.md','README.md','README-AR.md','ROLE.yaml','VERSION','CHANGELOG.md',
          'references/criteria-catalog.md','references/criteria-catalog.json',
          'references/reference-loading-policy.md','references/gate-criteria-map.json',
          'profiles/profile-registry.yaml','profiles/profile-policy.json',
          'contracts/plan-audit-report.schema.json','security/threat-and-permission-model.md',
          'validation/validate_audit_report.py','tools/verify_manifest.py','examples/sample-audit-report.json',
          'evaluation/evaluation-plan.md','evaluation/acceptance-scenarios.md',
          'evaluation/scenario-matrix.json','evaluation/scenario-result.schema.json','evaluation/run_scenario.py','evaluation/snapshot_readonly.py',
          'evaluation/fixtures/index.json','evaluation/fixtures/README.md','docs/RELEASE-IMPLEMENTATION-REPORT-AR.md'
        ]
        for path in required:
            with self.subTest(path=path): self.assertTrue((ROOT/path).is_file())

    def test_criteria_catalog_has_75_unique_ids_and_mandatory_metadata(self):
        c=json.loads((ROOT/'references/criteria-catalog.json').read_text(encoding='utf-8'))
        ids=[x['criterion_id'] for x in c['criteria']]
        self.assertEqual(len(ids),75); self.assertEqual(len(ids),len(set(ids)))
        fields={'criterion_id','name','description','requirement_type','requirement','applicability','verification_method','evidence_requirements','expected_outcome','impact_or_severity_guidance','source_references','limitations','owner_skill','criterion_version','profile_constraints','change_policy','mandatory_profiles','applicability_decision_rule'}
        for x in c['criteria']: self.assertTrue(fields.issubset(x.keys()))
        md=(ROOT/'references/criteria-catalog.md').read_text(encoding='utf-8')
        self.assertEqual(ids,re.findall(r'^\| (EPA-\d{3}) \|',md,re.M))

    def test_profile_policy_mandatory_set_matches_catalog(self):
        c=json.loads((ROOT/'references/criteria-catalog.json').read_text(encoding='utf-8'))
        p=json.loads((ROOT/'profiles/profile-policy.json').read_text(encoding='utf-8'))
        for item in c['criteria']:
            expected={pid for pid,profile in p['profiles'].items() if item['criterion_id'] in profile['mandatory_criteria_ids']}
            self.assertEqual(set(item['mandatory_profiles']),expected,item['criterion_id'])
        self.assertEqual(len(p['profiles']['FULL_PLAN_AUDIT']['mandatory_criteria_ids']),75)
        self.assertEqual(len(p['profiles']['DRAFT_PLAN_REVIEW']['mandatory_criteria_ids']),75)
        self.assertEqual(set(p['profiles']['FULL_PLAN_AUDIT']['required_gates']),{f'PG{i}' for i in range(9)})
        self.assertEqual(set(p['profiles']['EXECUTION_HANDOFF_REVIEW']['required_gates']),{f'PG{i}' for i in range(9)})

    def test_gate_map_covers_exactly_pg0_to_pg8_and_known_criteria(self):
        c=json.loads((ROOT/'references/criteria-catalog.json').read_text(encoding='utf-8'))
        g=json.loads((ROOT/'references/gate-criteria-map.json').read_text(encoding='utf-8'))
        self.assertEqual(set(g['gates']),{f'PG{i}' for i in range(9)})
        known={x['criterion_id'] for x in c['criteria']}
        for gate,ids in g['gates'].items():
            self.assertTrue(ids,gate); self.assertTrue(set(ids).issubset(known),gate)

    def test_acceptance_scenarios_and_fixtures_are_complete(self):
        text=(ROOT/'evaluation/acceptance-scenarios.md').read_text(encoding='utf-8')
        ids=re.findall(r'^\| (EPA-S\d{2}) \|',text,re.M)
        matrix=json.loads((ROOT/'evaluation/scenario-matrix.json').read_text(encoding='utf-8'))
        self.assertEqual(len(ids),56); self.assertEqual(len(ids),len(set(ids)))
        self.assertEqual(set(ids),{x['scenario_id'] for x in matrix['scenarios']})
        for s in matrix['scenarios']:
            self.assertTrue((ROOT/s['fixture_ref']).is_file(),s['scenario_id'])
            self.assertIn(s['required_profile'],matrix_profiles())

    def test_markdown_relative_links_resolve(self):
        for md in ROOT.rglob('*.md'):
            for target in re.findall(r'\[[^\]]+\]\(([^)]+)\)',md.read_text(encoding='utf-8')):
                if '://' in target or target.startswith(('#','mailto:')): continue
                resolved=(md.parent/target.split('#',1)[0]).resolve()
                with self.subTest(source=str(md.relative_to(ROOT)),target=target): self.assertTrue(resolved.exists())

    def test_role_and_skill_versions_match(self):
        role=(ROOT/'ROLE.yaml').read_text(encoding='utf-8')
        skill=(ROOT/'SKILL.md').read_text(encoding='utf-8')
        self.assertIn('version: 2.0.0',role)
        self.assertIn('version: "2.0.0"',skill)
        self.assertIn('name: execution-plan-auditor',skill)
        self.assertIn('risk_assessment_matrix: 1.0.0',role)

    def test_report_contract_version_and_non_authorization(self):
        schema=json.loads((ROOT/'contracts/plan-audit-report.schema.json').read_text(encoding='utf-8'))
        self.assertEqual(schema['properties']['schema_version']['const'],'2.0.0')
        report=json.loads((ROOT/'examples/sample-audit-report.json').read_text(encoding='utf-8'))
        self.assertEqual(report['schema_version'],'2.0.0')
        self.assertIs(report['execution_authorization'],False)

    def test_manifest_covers_all_package_files_and_hashes_match(self):
        self.assertEqual(verify_manifest(ROOT),[])


def matrix_profiles():
    p=json.loads((ROOT/'profiles/profile-policy.json').read_text(encoding='utf-8'))
    return set(p['profiles'])

if __name__=='__main__': unittest.main()
