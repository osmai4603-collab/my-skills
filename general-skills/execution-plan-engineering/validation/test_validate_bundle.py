from pathlib import Path
import json
import shutil
import tempfile
import unittest

from validate_bundle import ROOT, check_bundle


@unittest.skipUnless(
    (ROOT / "PACKAGE-MANIFEST.json").is_file(),
    "Suite-level bundle consistency tests require the parent suite layout (PACKAGE-MANIFEST.json).",
)
class BundleConsistencyTests(unittest.TestCase):
    def test_bundle_contracts_and_skill_metadata_are_consistent(self):
        self.assertEqual(check_bundle(ROOT), [])

    def test_bundle_rejects_tampered_qualification_count(self):
        with tempfile.TemporaryDirectory() as tmp:
            clone = Path(tmp) / "bundle"
            shutil.copytree(ROOT, clone)
            results_path = clone / "qualification-evidence/controlled-role-simulation/scenario-results.json"
            data = json.loads(results_path.read_text(encoding="utf-8"))
            data["counts"]["PASS"] = 69
            results_path.write_text(json.dumps(data), encoding="utf-8")
            errors = check_bundle(clone)
            self.assertTrue(any("70 PASS and 0 FAIL" in error for error in errors), errors)

    def test_bundle_rejects_missing_scenario_result_artifact(self):
        with tempfile.TemporaryDirectory() as tmp:
            clone = Path(tmp) / "bundle"
            shutil.copytree(ROOT, clone)
            missing = clone / "qualification-evidence/controlled-role-simulation/scenario-evidence/PE-01/result.json"
            missing.unlink()
            errors = check_bundle(clone)
            self.assertTrue(any("missing required file: qualification-evidence/controlled-role-simulation/scenario-evidence/PE-01/result.json" in error for error in errors), errors)


if __name__ == "__main__":
    unittest.main()
