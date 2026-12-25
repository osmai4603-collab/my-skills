#!/usr/bin/env python3
"""Run the v2.4.0 Python validation test suite.

The structural validator and conformance generator are documented as separate
commands in validation/README.md so their outputs remain independently visible.
"""
from __future__ import annotations
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    command = [sys.executable, "-m", "pytest", "-q", "validation"]
    print("+", " ".join(command), flush=True)
    try:
        result = subprocess.run(
            command, cwd=ROOT, timeout=120, stdin=subprocess.DEVNULL, check=False
        )
    except subprocess.TimeoutExpired:
        print("VALIDATION_TIMEOUT: Python test suite exceeded 120 seconds", file=sys.stderr)
        return 124
    return result.returncode


if __name__ == "__main__":
    raise SystemExit(main())
