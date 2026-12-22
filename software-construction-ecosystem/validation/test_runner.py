#!/usr/bin/env python3
"""Self-contained ecosystem validation runner; no project-local venv path is assumed."""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def run(command: list[str]) -> None:
    print("+", " ".join(command), flush=True)
    result = subprocess.run(command, cwd=ROOT)
    if result.returncode:
        raise SystemExit(result.returncode)


def main() -> None:
    run([sys.executable, "validation/validate_ecosystem.py"])
    run([sys.executable, "-m", "pytest", "-q", "validation"])


if __name__ == "__main__":
    main()
