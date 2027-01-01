#!/usr/bin/env python3
"""Separate Integrity, Reproducibility, and Behavioral Qualification verification (FIX-003)."""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any

VALIDATION_DIR = Path(__file__).resolve().parent
if str(VALIDATION_DIR) not in sys.path:
    sys.path.insert(0, str(VALIDATION_DIR))

from validate_bundle import ROOT, check_bundle


def compare_qualification_results(
    recorded: dict[str, Any],
    reproduced: dict[str, Any],
) -> list[str]:
    """Compare recorded scenario results against a fresh controlled run."""
    mismatches: list[str] = []
    rec_counts = recorded.get("counts", {})
    rep_counts = reproduced.get("counts", {})
    if rec_counts != rep_counts:
        mismatches.append(f"counts mismatch: recorded={rec_counts} vs reproduced={rep_counts}")

    rec_map = {
        item["test_id"]: item.get("status")
        for item in recorded.get("scenarios", [])
        if isinstance(item, dict) and item.get("test_id")
    }
    rep_map = {
        item["test_id"]: item.get("status")
        for item in reproduced.get("scenarios", [])
        if isinstance(item, dict) and item.get("test_id")
    }
    all_ids = sorted(set(rec_map) | set(rep_map))
    for tid in all_ids:
        if rec_map.get(tid) != rep_map.get(tid):
            mismatches.append(
                f"scenario {tid} status mismatch: recorded={rec_map.get(tid)!r} vs reproduced={rep_map.get(tid)!r}"
            )
    return mismatches


def verify_reproducibility(
    root: Path = ROOT,
    recorded_results_path: Path | None = None,
) -> tuple[bool, dict[str, Any]]:
    """Run Integrity, Reproducibility, and Behavioral Qualification as three distinct layers."""
    integrity_errors = check_bundle(root)
    integrity_ok = len(integrity_errors) == 0

    recorded_path = recorded_results_path or (
        root / "qualification-evidence/v5.0.0-controlled-role-simulation/scenario-results.json"
    )
    runner_path = root / "execution-plan-engineering/validation/run_behavioral_qualification.py"

    reproducibility_errors: list[str] = []
    behavioral_errors: list[str] = []
    reproduced_summary: dict[str, Any] = {}

    with tempfile.TemporaryDirectory() as tmp:
        out_dir = Path(tmp) / "repro-run"
        proc = subprocess.run(
            [sys.executable, str(runner_path), "--output-dir", str(out_dir), "--clean"],
            cwd=str(root),
            capture_output=True,
            text=True,
            check=False,
        )
        fresh_path = out_dir / "scenario-results.json"
        if proc.returncode != 0 or not fresh_path.is_file():
            reproducibility_errors.append(
                f"behavioral runner failed (rc={proc.returncode}): {proc.stderr.strip() or proc.stdout.strip()}"
            )
        else:
            reproduced = json.loads(fresh_path.read_text(encoding="utf-8"))
            reproduced_summary = {
                "total": len(reproduced.get("scenarios", [])),
                "counts": reproduced.get("counts"),
            }
            if reproduced.get("counts", {}).get("PASS") != 70 or reproduced.get("counts", {}).get("FAIL") != 0:
                behavioral_errors.append(
                    f"fresh behavioral run did not achieve 70 PASS / 0 FAIL: {reproduced.get('counts')}"
                )
            if not recorded_path.is_file():
                reproducibility_errors.append(f"missing recorded results: {recorded_path}")
            else:
                recorded = json.loads(recorded_path.read_text(encoding="utf-8"))
                reproducibility_errors.extend(compare_qualification_results(recorded, reproduced))

    reproducibility_ok = len(reproducibility_errors) == 0
    behavioral_ok = len(behavioral_errors) == 0 and bool(reproduced_summary)
    overall_ok = integrity_ok and reproducibility_ok and behavioral_ok

    report = {
        "overall_pass": overall_ok,
        "layers": {
            "integrity_validation": {"pass": integrity_ok, "errors": integrity_errors},
            "reproducibility_validation": {"pass": reproducibility_ok, "errors": reproducibility_errors},
            "behavioral_qualification": {
                "pass": behavioral_ok,
                "errors": behavioral_errors,
                "summary": reproduced_summary,
            },
        },
    }
    return overall_ok, report


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="output JSON report")
    parser.add_argument("--recorded", type=Path, default=None, help="override recorded scenario-results.json path")
    args = parser.parse_args()

    ok, report = verify_reproducibility(ROOT, args.recorded)
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        for name, layer in report["layers"].items():
            status = "PASS" if layer["pass"] else "FAIL"
            print(f"{status}: {name}")
            for err in layer["errors"]:
                print(f"  ERROR: {err}")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
