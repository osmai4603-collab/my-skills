from pathlib import Path
import unittest

from validate_bundle import ROOT, check_bundle


class BundleConsistencyTests(unittest.TestCase):
    def test_bundle_contracts_and_skill_metadata_are_consistent(self):
        self.assertEqual(check_bundle(ROOT), [])


if __name__ == "__main__":
    unittest.main()
