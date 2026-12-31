#!/usr/bin/env python3
"""Verify that a split plan directory (Section 11) stays in sync with execution-plan.json."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any


def check_markdown_sync(plan_dir: Path, plan: dict[str, Any] | None = None) -> list[str]:
    errors: list[str] = []
    manifest_path = plan_dir / "execution-plan.json"
    if plan is None:
        if not manifest_path.is_file():
            return [f"missing execution-plan.json in {plan_dir}"]
        try:
            plan = json.loads(manifest_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            return [f"cannot parse execution-plan.json: {exc}"]

    for req_file in ("README.md", "decisions.md", "change-log.md"):
        if not (plan_dir / req_file).is_file():
            errors.append(f"missing required plan markdown file: {req_file}")

    phases_dir = plan_dir / "phases"
    if not phases_dir.is_dir():
        errors.append("missing required phases/ directory")
        return errors

    readme_text = (plan_dir / "README.md").read_text(encoding="utf-8") if (plan_dir / "README.md").is_file() else ""
    plan_id = plan.get("plan_id", "")
    if plan_id and plan_id not in readme_text:
        errors.append(f"README.md does not reference plan_id {plan_id}")

    phase_files = list(phases_dir.glob("*.md"))
    for phase in plan.get("phases", []):
        if not isinstance(phase, dict):
            continue
        pid = phase.get("phase_id", "")
        matching = [f for f in phase_files if f.name.startswith(f"{pid}-") or f.name == f"{pid}.md"]
        if not matching:
            errors.append(f"missing phase markdown file for {pid} under phases/")
            continue
        phase_text = matching[0].read_text(encoding="utf-8")
        if f"phases/{matching[0].name}" not in readme_text:
            errors.append(f"README.md does not link to phases/{matching[0].name}")
        for tid in phase.get("work_package_ids", []):
            if tid not in phase_text:
                errors.append(f"phase file phases/{matching[0].name} is missing work_package_id {tid}")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan_dir", type=Path, help="path to <project-root>/docs/plans/<plan-slug>")
    args = parser.parse_args()
    errors = check_markdown_sync(args.plan_dir)
    for err in errors:
        print(f"ERROR: {err}")
    if errors:
        print(f"FAILED: {len(errors)} markdown sync error(s)")
        return 1
    print("PASS: plan markdown bundle is synchronized with execution-plan.json")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
