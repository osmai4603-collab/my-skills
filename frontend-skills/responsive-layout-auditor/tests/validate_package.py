#!/usr/bin/env python3
"""Structural validator for the Responsive Layout Auditor skill package.

Run from the skill directory:
    python3 tests/validate_package.py

This validates package structure and references. It does not prove that the
skill's reasoning is correct; use test-scenarios.md for behavioral validation.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXPECTED_VERSION = "2.0.0"
REQUIRED_FILES = [
    "SKILL.md",
    "README.md",
    "CHANGELOG.md",
    "references/standards-and-measurement.md",
    "references/platform-profiles.md",
    "references/audit-methodology.md",
    "references/test-catalog.md",
    "references/evidence-and-classification.md",
    "references/audit-checklist.md",
    "templates/audit-report.md",
    "templates/finding-template.md",
    "templates/responsive-test-matrix.md",
    "templates/remediation-plan.md",
    "tests/test-scenarios.md",
    "tests/acceptance-criteria.md",
    "tests/validate_package.py",
]


def fail(message: str, errors: list[str]) -> None:
    errors.append(message)


def main() -> int:
    errors: list[str] = []

    for relative in REQUIRED_FILES:
        if not (ROOT / relative).is_file():
            fail(f"Missing required file: {relative}", errors)

    skill_path = ROOT / "SKILL.md"
    if skill_path.exists():
        skill = skill_path.read_text(encoding="utf-8")
        if not skill.startswith("---\n"):
            fail("SKILL.md is missing YAML front matter", errors)
        if not re.search(r"(?m)^version:\s*" + re.escape(EXPECTED_VERSION) + r"\s*$", skill):
            fail(f"SKILL.md version must be {EXPECTED_VERSION}", errors)

        # Validate local Markdown links in SKILL.md and all package Markdown files.
        for md_path in ROOT.rglob("*.md"):
            content = md_path.read_text(encoding="utf-8")
            for target in re.findall(r"\[[^\]]*\]\(([^)]+)\)", content):
                target = target.strip().split("#", 1)[0]
                if not target or re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*://", target):
                    continue
                resolved = (md_path.parent / target).resolve()
                if not resolved.exists():
                    fail(f"Broken local link in {md_path.relative_to(ROOT)}: {target}", errors)

    for filename in ("README.md", "CHANGELOG.md"):
        path = ROOT / filename
        if path.exists() and EXPECTED_VERSION not in path.read_text(encoding="utf-8"):
            fail(f"{filename} does not mention version {EXPECTED_VERSION}", errors)

    scenarios = ROOT / "tests/test-scenarios.md"
    if scenarios.exists():
        content = scenarios.read_text(encoding="utf-8")
        ids = re.findall(r"(?m)^##\s+(TS-\d{2})\s+—", content)
        if len(ids) < 15:
            fail(f"Expected at least 10 behavioral scenarios; found {len(ids)}", errors)
        if len(ids) != len(set(ids)):
            fail("Duplicate test scenario IDs found", errors)

    required_sections = [
        "## 1. الهوية والهدف",
        "## 3. قواعد إلزامية تمنع النتائج المضللة",
        "## 6. سير العمل الإلزامي",
        "## 7. بوابة الجودة",
        "## 8. المخرجات المطلوبة",
    ]
    if skill_path.exists():
        content = skill_path.read_text(encoding="utf-8")
        for section in required_sections:
            if section not in content:
                fail(f"Missing required section in SKILL.md: {section}", errors)

    if errors:
        print("PACKAGE VALIDATION: FAIL")
        for error in errors:
            print(f"- {error}")
        return 1

    print("PACKAGE VALIDATION: PASS")
    print(f"Version: {EXPECTED_VERSION}")
    print(f"Required files: {len(REQUIRED_FILES)}")
    print("Behavioral scenarios: structurally present (run manually against the agent)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
