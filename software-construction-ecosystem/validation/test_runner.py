#!/usr/bin/env python3
"""Minimal test runner (P3-03).
Runs ecosystem validators and pytest contract tests.
"""
from __future__ import annotations
import subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def run(cmd):
    print("+", " ".join(cmd))
    r = subprocess.call(cmd, cwd=ROOT)
    if r != 0:
        raise SystemExit(r)

def main():
    py = sys.executable
    run([py, "validation/validate_ecosystem.py"])
    run([py, "-m", "pytest", "-q", "validation/test_contracts.py", "validation/test_remediation_completion.py"])

if __name__ == "__main__":
    main()
