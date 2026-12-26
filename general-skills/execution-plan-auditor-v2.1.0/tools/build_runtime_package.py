#!/usr/bin/env python3
"""Build a runtime-only ZIP that excludes evaluator-only qualification assets."""
from __future__ import annotations
import argparse
from pathlib import Path
import zipfile

ROOT = Path(__file__).resolve().parents[1]
PACKAGE_NAME = "execution-plan-auditor-v2.1.0"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    output = args.output.resolve()
    output.parent.mkdir(parents=True, exist_ok=True)
    entries = [line.strip() for line in (ROOT / "deployment/runtime-files.txt").read_text(encoding="utf-8").splitlines() if line.strip() and not line.lstrip().startswith("#")]
    files: list[Path] = []
    for entry in entries:
        candidate = ROOT / entry
        if candidate.is_dir():
            files.extend(path for path in candidate.rglob("*") if path.is_file())
        elif candidate.is_file():
            files.append(candidate)
        else:
            raise FileNotFoundError(f"Runtime entry not found: {entry}")
    files = sorted(set(files))
    forbidden = ("evaluation", "tests", "docs", "deployment")
    if any(any(part in forbidden for part in path.relative_to(ROOT).parts) for path in files):
        raise RuntimeError("Runtime allowlist includes evaluator-only material")
    if output == ROOT or ROOT in output.parents:
        raise RuntimeError("Output ZIP must be outside the package root")
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for path in files:
            archive.write(path, Path(PACKAGE_NAME) / path.relative_to(ROOT))
    print(f"Created {output} with {len(files)} runtime files")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
