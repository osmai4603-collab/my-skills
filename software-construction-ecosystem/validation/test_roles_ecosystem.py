"""Focused regression tests for role-package ecosystem validation."""

from contextlib import redirect_stdout
from copy import deepcopy
from io import StringIO
import json
from pathlib import Path
import runpy
import unittest


ROOT = Path(__file__).resolve().parents[1]
VALIDATOR = Path(__file__).with_name('validate_ecosystem.py')


class RoleEcosystemValidationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        output = StringIO()
        with redirect_stdout(output):
            cls.validator = runpy.run_path(str(VALIDATOR), run_name='role_validator_tests')
        cls.validator_output = output.getvalue()
        cls.yaml = cls.validator['yaml']
        cls.jsonschema = cls.validator['jsonschema']

    def test_full_validator_preserves_legacy_checks_and_accepts_all_roles(self):
        self.assertIn('ROLE_PACKAGES=16', self.validator_output)
        self.assertIn('ROLE_MANIFESTS_VALIDATED=16', self.validator_output)
        self.assertIn('NEW_SKILLS=10', self.validator_output)
        self.assertIn('TOTAL_ERRORS=0', self.validator_output)

    def test_role_manifests_validate_and_reject_unsafe_verdict_authority(self):
        schema = json.loads((ROOT / 'contracts/json-schema/role-manifest.schema.json').read_text(encoding='utf-8'))
        validator = self.jsonschema.Draft202012Validator(schema)
        manifest_path = ROOT / 'roles/product-manager/ROLE.yaml'
        manifest = self.yaml.safe_load(manifest_path.read_text(encoding='utf-8'))
        validate = self.validator['validate_role_manifest_data']

        self.assertEqual([], validate('product-manager', manifest, validator))

        unsafe = deepcopy(manifest)
        unsafe['audit_routing']['can_issue_verdict'] = True
        messages = validate('product-manager', unsafe, validator)
        self.assertTrue(any('ROLE_MANIFEST_SCHEMA_INVALID' in message for message in messages))
        self.assertIn('ROLE_VERDICT_AUTHORITY_UNSAFE: product-manager', messages)

    def test_role_manifest_rejects_wrong_identity_and_missing_schema_field(self):
        schema = json.loads((ROOT / 'contracts/json-schema/role-manifest.schema.json').read_text(encoding='utf-8'))
        validator = self.jsonschema.Draft202012Validator(schema)
        manifest = self.yaml.safe_load((ROOT / 'roles/product-manager/ROLE.yaml').read_text(encoding='utf-8'))
        validate = self.validator['validate_role_manifest_data']

        wrong_role = deepcopy(manifest)
        wrong_role['role_id'] = 'software-construction.role.other-role'
        self.assertIn('ROLE_MANIFEST_ID_MISMATCH: product-manager', validate('product-manager', wrong_role, validator))

        incomplete = deepcopy(manifest)
        del incomplete['audit_routing']
        self.assertTrue(any('ROLE_MANIFEST_SCHEMA_INVALID' in message for message in validate('product-manager', incomplete, validator)))

    def test_skill_index_rejects_invalid_count_paths_and_duplicate_outputs(self):
        role = ROOT / 'roles/api-contract-architect'
        index = self.yaml.safe_load((role / 'skills/_index.yaml').read_text(encoding='utf-8'))
        skill_dirs = {path.name for path in (role / 'skills').iterdir() if path.is_dir()}
        validate = self.validator['validate_role_index_data']

        self.assertEqual([], validate('api-contract-architect', index, skill_dirs, '1.0.0'))

        too_few = deepcopy(index)
        too_few['skills'] = too_few['skills'][:2]
        self.assertTrue(any('ROLE_SKILL_COUNT_INVALID' in message for message in validate('api-contract-architect', too_few, skill_dirs, '1.0.0')))

        bad_path = deepcopy(index)
        bad_path['skills'][0]['path'] = 'skills/../outside/'
        self.assertTrue(any('ROLE_SKILL_PATH_INVALID' in message for message in validate('api-contract-architect', bad_path, skill_dirs, '1.0.0')))

        duplicate_output = deepcopy(index)
        duplicate_output['skills'][1]['owned_outputs'] = duplicate_output['skills'][0]['owned_outputs'][:]
        self.assertTrue(any('ROLE_SKILL_OUTPUT_HAS_MULTIPLE_OWNERS' in message for message in validate('api-contract-architect', duplicate_output, skill_dirs, '1.0.0')))

    def test_products_require_schema_links_and_product_brief_owner(self):
        role = ROOT / 'roles/product-manager'
        products_path = role / 'contracts/produces.yaml'
        products = self.yaml.safe_load(products_path.read_text(encoding='utf-8'))
        validate = self.validator['validate_role_products_data']

        self.assertEqual([], validate('product-manager', products, role, ROOT))

        missing_brief = deepcopy(products)
        missing_brief['produces'][0]['artifact_id'] = 'OtherProduct'
        messages = validate('product-manager', missing_brief, role, ROOT)
        self.assertIn('PRODUCT_BRIEF_NOT_DECLARED: product-manager', messages)

        broken_schema = deepcopy(products)
        broken_schema['produces'][0]['schema'] = 'contracts/schemas/missing.schema.json'
        self.assertTrue(any('ROLE_PRODUCT_SCHEMA_LINK_BROKEN' in message for message in validate('product-manager', broken_schema, role, ROOT)))

        escaping_schema = deepcopy(products)
        escaping_schema['produces'][0]['schema'] = '/etc/passwd'
        self.assertTrue(any('ROLE_PRODUCT_SCHEMA_LINK_ESCAPES_ROOT' in message for message in validate('product-manager', escaping_schema, role, ROOT)))

        wrong_schema = deepcopy(products)
        wrong_schema['produces'][0]['schema'] = 'software-construction-ecosystem/contracts/json-schema/design-artifact.schema.json'
        self.assertIn('PRODUCT_BRIEF_SCHEMA_REFERENCE_INVALID: product-manager', validate('product-manager', wrong_schema, role, ROOT))

    def test_markdown_links_reject_missing_and_root_escaping_targets(self):
        source = ROOT / 'roles/product-manager/README.md'
        check_links = self.validator['markdown_link_errors']

        broken = check_links('[missing](not-present.md)', source, ROOT)
        self.assertTrue(any('BROKEN_LINK' in message for message in broken))

        escaping = check_links('[outside](../../../../outside.md)', source, ROOT)
        self.assertTrue(any('LINK_ESCAPES_ROOT' in message for message in escaping))


if __name__ == '__main__':
    unittest.main()
