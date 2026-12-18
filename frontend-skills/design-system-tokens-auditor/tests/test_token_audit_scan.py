import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import token_audit_scan as scanner  # noqa: E402


class ScannerTests(unittest.TestCase):
    def test_detects_color_and_dimension_candidates(self):
        fixture = ROOT / "tests" / "fixtures" / "sample.css"
        candidates = scanner.scan_direct_value_candidates(fixture, fixture.read_text(encoding="utf-8"))
        kinds = [item["kind"] for item in candidates]
        self.assertIn("color", kinds)
        self.assertIn("dimension", kinds)
        values = [item["value"] for item in candidates]
        self.assertIn("#336699", values)
        self.assertIn("13px", values)

    def test_detects_motion_time_candidates(self):
        path = Path("src/components/button.css")
        candidates = scanner.scan_direct_value_candidates(path, ".button { transition-duration: 180ms; }\n")
        self.assertTrue(any(item["kind"] == "dimension" and item["value"] == "180ms" for item in candidates))

    def test_removes_block_comment_candidates(self):
        path = ROOT / "tests" / "fixtures" / "sample.css"
        candidates = scanner.scan_direct_value_candidates(path, path.read_text(encoding="utf-8"))
        contexts = "\n".join(item["context"] for item in candidates)
        self.assertNotIn("ignored", contexts)

    def test_dtcg_simple_reference_checks(self):
        fixture = ROOT / "tests" / "fixtures" / "tokens.json"
        report = scanner.analyze_dtcg_json([fixture])
        self.assertEqual(report["token_count"], 5)
        self.assertEqual(len(report["unresolved_references"]), 1)
        self.assertEqual(len(report["circular_references"]), 1)
        self.assertEqual(report["unresolved_references"][0]["to"], "color.missing")

    def test_run_scan_reports_inventory(self):
        fixture_dir = ROOT / "tests" / "fixtures"
        report = scanner.run_scan([fixture_dir], scanner.DEFAULT_EXCLUDED_DIRS, 100)
        self.assertGreaterEqual(report["inventory"]["analyzed_files"], 2)
        self.assertIn("direct_value_candidates", report)
        self.assertIn("json_token_analysis", report)

    def test_max_files_warning_only_when_scan_is_truncated(self):
        fixture = ROOT / "tests" / "fixtures" / "sample.css"
        files, warnings = scanner._iter_files([fixture], scanner.DEFAULT_EXCLUDED_DIRS, 1)
        self.assertEqual(len(files), 1)
        self.assertEqual(warnings, [])
        files, warnings = scanner._iter_files([ROOT / "tests" / "fixtures"], scanner.DEFAULT_EXCLUDED_DIRS, 1)
        self.assertEqual(len(files), 1)
        self.assertTrue(any("inventory may be incomplete" in warning for warning in warnings))

    def test_finding_example_matches_schema_when_jsonschema_is_available(self):
        try:
            import jsonschema
        except ImportError:
            self.skipTest("jsonschema is optional and not required by the scanner")
        schema = json.loads((ROOT / "references" / "finding-schema.json").read_text(encoding="utf-8"))
        example = json.loads((ROOT / "references" / "finding-example.json").read_text(encoding="utf-8"))
        jsonschema.validate(instance=example, schema=schema)

    def test_invalid_json_is_reported_not_crashed(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            bad = Path(temp_dir) / "tokens.json"
            bad.write_text("{ invalid", encoding="utf-8")
            report = scanner.analyze_dtcg_json([bad])
            self.assertEqual(report["token_count"], 0)
            self.assertEqual(len(report["parse_errors"]), 1)


if __name__ == "__main__":
    unittest.main()
