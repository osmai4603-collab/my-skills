#!/usr/bin/env python3
"""Run ecosystem checks and all Python tests with bounded, visible execution."""
from __future__ import annotations
import subprocess
import sys
from pathlib import Path
import pytest

ROOT = Path(__file__).resolve().parents[1]

def run(command: list[str], timeout: int = 180) -> None:
    print("+", " ".join(command), flush=True)
    try:
        result = subprocess.run(command, cwd=ROOT, timeout=timeout)
    except subprocess.TimeoutExpired as exc:
        raise SystemExit(f"VALIDATION_TIMEOUT after {timeout}s: {' '.join(command)}") from exc
    if result.returncode:
        raise SystemExit(result.returncode)

def main() -> int:
    run([sys.executable, "validation/skill_conformance.py", "generate"])
    run([sys.executable, "validation/validate_ecosystem.py"])
    run([sys.executable, "validation/skill_conformance.py", "validate"])
    print("+ pytest -q validation (in-process)", flush=True)
    return int(pytest.main(["-q", "validation"]))

if __name__ == "__main__":
    raise SystemExit(main())
