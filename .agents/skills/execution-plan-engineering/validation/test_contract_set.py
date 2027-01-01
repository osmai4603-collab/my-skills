from __future__ import annotations
import copy
import json
import unittest
from pathlib import Path
from validate_contracts import validate_contract, validate_contract_set

BASE = Path(__file__).parent.parent / 'templates' / 'contracts'
def load(name): return json.loads((BASE / name).read_text(encoding='utf-8'))

class ContractSetTests(unittest.TestCase):
    def setUp(self):
        self.wp = load('work-package.example.json')
        self.ex = load('execution-contract.example.json')
        self.ver = load('verification-contract.example.json')

    def test_example_contracts_are_schema_valid(self):
        self.assertEqual(validate_contract('work-package', self.wp), [])
        self.assertEqual(validate_contract('execution', self.ex), [])
        self.assertEqual(validate_contract('verification', self.ver), [])

    def test_expected_revision_is_enforced_for_execution(self):
        self.assertTrue(any('work_package_revision' in e for e in validate_contract('execution', self.ex, expected_contract_revision=9)))

    def test_expected_revision_is_enforced_for_verification(self):
        self.assertTrue(any('work_package_revision' in e for e in validate_contract('verification', self.ver, expected_contract_revision=9)))

    def test_consistent_contract_set_passes(self):
        self.assertEqual(validate_contract_set(self.wp, self.ex, self.ver), [])

    def test_work_package_identity_mismatch_fails(self):
        self.ex['work_package_id'] = 'P2-99'
        self.assertTrue(any('work_package_id' in e for e in validate_contract_set(self.wp, self.ex, self.ver)))

    def test_revision_mismatch_fails(self):
        self.ver['work_package_revision'] = 2
        self.assertTrue(any('work_package_revision' in e for e in validate_contract_set(self.wp, self.ex, self.ver)))

    def test_missing_acceptance_coverage_fails(self):
        self.ver['criterion_coverage'] = []
        self.assertTrue(any('missing acceptance criteria' in e for e in validate_contract_set(self.wp, self.ex, self.ver)))

    def test_unknown_acceptance_coverage_fails(self):
        self.ver['criterion_coverage'][0]['criterion_id'] = 'AC-999'
        errors = validate_contract_set(self.wp, self.ex, self.ver)
        self.assertTrue(any('missing acceptance criteria' in e for e in errors))
        self.assertTrue(any('unknown acceptance criteria' in e for e in errors))

if __name__ == '__main__': unittest.main()
