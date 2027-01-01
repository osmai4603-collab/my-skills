"""Positive and negative separation tests for SCE-SKL-SEP-001 v1.0.0."""

from __future__ import annotations

import shutil
import sys
import tempfile
import unittest
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(SKILL_ROOT / "development" / "build"))
sys.path.insert(0, str(SKILL_ROOT / "development" / "validation"))

from build_runtime import BuildError, build_runtime  # noqa: E402
from validate_runtime import validate_runtime  # noqa: E402


class SeparationTests(unittest.TestCase):
    def _copy_skill(self, dst: Path) -> Path:
        target = dst / SKILL_ROOT.name
        shutil.copytree(
            SKILL_ROOT,
            target,
            ignore=shutil.ignore_patterns("dist", "__pycache__", "*.pyc"),
        )
        return target

    def test_build_and_validate_runtime_reproducible(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            out1 = Path(tmp) / "r1"
            out2 = Path(tmp) / "r2"
            res1 = build_runtime(SKILL_ROOT, out1)
            res2 = build_runtime(SKILL_ROOT, out2)
            self.assertEqual(res1["artifact_sha256"], res2["artifact_sha256"])
            val = validate_runtime(SKILL_ROOT, out1)
            self.assertEqual(val["status"], "PASS", msg=str(val["errors"]))
            self.assertEqual(val["leakage_scan_status"], "PASS")
            self.assertEqual(val["smoke_test_status"], "PASS")
            self.assertEqual(val["host_qualification_status"], "NOT_ASSESSED")
            self.assertEqual(val["release_approval_status"], "PENDING")

    def test_unclassified_file_fails_build(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            copied = self._copy_skill(Path(tmp))
            (copied / "mystery-unclassified.txt").write_text("oops", encoding="utf-8")
            with self.assertRaises(BuildError) as ctx:
                build_runtime(copied, Path(tmp) / "out")
            self.assertIn("Unclassified file", str(ctx.exception))

    def test_missing_required_file_fails_build(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            copied = self._copy_skill(Path(tmp))
            (copied / "VERSION").unlink()
            with self.assertRaises(BuildError) as ctx:
                build_runtime(copied, Path(tmp) / "out")
            self.assertIn("Missing required runtime files", str(ctx.exception))

    def test_symlink_fails_build(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            copied = self._copy_skill(Path(tmp))
            outside = Path(tmp) / "outside-secret.txt"
            outside.write_text("secret", encoding="utf-8")
            (copied / "references" / "bad-link.md").symlink_to(outside)
            with self.assertRaises(BuildError) as ctx:
                build_runtime(copied, Path(tmp) / "out")
            self.assertIn("Symlink", str(ctx.exception))

    def test_secret_pattern_fails_redacted_leakage_scan(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            copied = self._copy_skill(Path(tmp))
            out = Path(tmp) / "out"
            fake_key = "AKIA" + "0123456789ABCDEF"
            (copied / "references" / "notes.md").write_text(
                f"leaked={fake_key}\n", encoding="utf-8"
            )
            build_runtime(copied, out)
            val = validate_runtime(copied, out)
            self.assertEqual(val["status"], "FAIL")
            self.assertEqual(val["leakage_scan_status"], "FAIL")
            # Redacted reporting MUST NOT echo the matched secret value
            self.assertNotIn(fake_key, str(val))


if __name__ == "__main__":
    unittest.main()
