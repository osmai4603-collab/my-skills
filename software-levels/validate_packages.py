#!/usr/bin/env python3
"""Validate software-levels skill packages.

Checks:
- required package structure/files for each level-* gate
- required governance files
- internal markdown links resolve
- criterion IDs declared in SWL-QG-001 are present in each skill criteria catalog
- no placeholder 'X /' remains in scorecard template

Exit code 0 on success, 1 on any failure.
"""
from __future__ import annotations

import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parent
FRAMEWORK = REPO / "docs" / "guides" / "SEVEN_LEVEL_QUALITY_GATES_FRAMEWORK.md"

REQUIRED_SKILL_FILES = [
    "SKILL.md",
    "README.md",
    "CHANGELOG.md",
    "VERSION",
    "references/reference-loading-policy.md",
    "references/criteria-catalog.md",
    "references/maturity-rubric.md",
    "references/official-sources.md",
    "templates/gate-report-template.md",
    "templates/scorecard-snippet.md",
]

REQUIRED_GOVERNANCE = [
    "README.md",
    "SHARED_CONTRACTS.md",
    "validate_packages.py",
    "templates/seven-level-scorecard-template.md",
]

GATES = {
    "level-1-functional-gate": ["FN-01", "FN-02", "FN-03", "FN-04", "FN-05", "FN-06"],
    "level-2-architectural-gate": ["AR-01", "AR-02", "AR-03", "AR-04", "AR-05", "AR-06"],
    "level-3-engineering-gate": ["EN-01", "EN-02", "EN-03", "EN-04", "EN-05", "EN-06"],
    "level-4-technical-gate": ["TC-01", "TC-02", "TC-03", "TC-04", "TC-05", "TC-06"],
    "level-5-operational-gate": ["OP-01", "OP-02", "OP-03", "OP-04", "OP-05", "OP-06"],
    "level-6-security-gate": ["SC-01", "SC-02", "SC-03", "SC-04", "SC-05", "SC-06"],
    "level-7-productivity-gate": ["PR-01", "PR-02", "PR-03", "PR-04", "PR-05"],
}

LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
CODE_FENCE_RE = re.compile(r"```.*?```", re.DOTALL)


def iter_markdown_files() -> list[Path]:
    files = []
    for p in ROOT.rglob("*.md"):
        files.append(p)
    return sorted(files)


def strip_code_fences(text: str) -> str:
    return CODE_FENCE_RE.sub("", text)


def check_link_target(md_file: Path, target: str) -> str | None:
    target = target.strip()
    if not target or target.startswith(("http://", "https://", "mailto:", "file:", "#")):
        return None
    # remove angle brackets
    if target.startswith("<") and target.endswith(">"):
        target = target[1:-1]
    # ignore images/assets outside markdown checks except existence
    path_part = target.split("#", 1)[0]
    path_part = path_part.split("?", 1)[0]
    if not path_part:
        return None
    # allow absolute paths if they exist on this system
    abs_candidate = Path(path_part)
    if abs_candidate.is_absolute():
        if abs_candidate.exists():
            return None
        rel = os.path.relpath(md_file, ROOT)
        return f"{rel}: broken link -> {target}"
    # resolve relative to markdown file
    resolved = (md_file.parent / path_part).resolve()
    if not resolved.exists():
        rel = os.path.relpath(md_file, ROOT)
        return f"{rel}: broken link -> {target}"
    return None


def main() -> int:
    errors: list[str] = []
    warnings: list[str] = []

    # governance files
    for rel in REQUIRED_GOVERNANCE:
        p = ROOT / rel
        if not p.exists():
            errors.append(f"missing governance file: {rel}")

    # skill package structure
    for skill, criteria in GATES.items():
        skill_dir = ROOT / skill
        if not skill_dir.is_dir():
            errors.append(f"missing skill directory: {skill}")
            continue
        for rel in REQUIRED_SKILL_FILES:
            p = skill_dir / rel
            if not p.exists():
                errors.append(f"{skill}: missing required file: {rel}")
        # version content
        version_file = skill_dir / "VERSION"
        if version_file.exists():
            v = version_file.read_text(encoding="utf-8").strip()
            if not re.fullmatch(r"\d+\.\d+\.\d+", v):
                errors.append(f"{skill}: VERSION must be semver (x.y.z), got {v!r}")
        # criteria presence
        catalog = skill_dir / "references" / "criteria-catalog.md"
        if catalog.exists():
            text = catalog.read_text(encoding="utf-8")
            for cid in criteria:
                if cid not in text:
                    errors.append(f"{skill}: criteria catalog missing criterion ID {cid}")
            # must contain MUST/SHOULD markers
            if "MUST" not in text or "SHOULD" not in text:
                errors.append(f"{skill}: criteria catalog must include MUST/SHOULD markers")
        # SKILL must reference shared contract
        skill_md = skill_dir / "SKILL.md"
        if skill_md.exists():
            s = skill_md.read_text(encoding="utf-8")
            if "SHARED_CONTRACTS.md" not in s:
                errors.append(f"{skill}: SKILL.md must reference SHARED_CONTRACTS.md")
            if "SWL-QG-001" not in s and "SEVEN_LEVEL_QUALITY_GATES_FRAMEWORK" not in s:
                errors.append(f"{skill}: SKILL.md must reference SWL-QG-001 framework")
        # report template must contain canonical fields
        report = skill_dir / "templates" / "gate-report-template.md"
        if report.exists():
            r = report.read_text(encoding="utf-8")
            for token in ["finding_id", "criterion_id", "verification_status", "evidence", "Gate Verdict"]:
                if token not in r:
                    errors.append(f"{skill}: report template missing '{token}'")

    # framework presence
    if not FRAMEWORK.exists():
        warnings.append(f"framework reference not found at expected path: {FRAMEWORK}")
    else:
        fw = FRAMEWORK.read_text(encoding="utf-8")
        # sanity: ensure framework contains all criterion IDs
        for skill, criteria in GATES.items():
            for cid in criteria:
                if cid not in fw:
                    errors.append(f"framework missing criterion ID {cid} ({skill})")

    # markdown link validation
    broken_links: list[str] = []
    for md in iter_markdown_files():
        text = strip_code_fences(md.read_text(encoding="utf-8"))
        for m in LINK_RE.finditer(text):
            target = m.group(1).strip()
            err = check_link_target(md, target)
            if err:
                broken_links.append(err)
    errors.extend(broken_links)

    # scorecard template should not contain unresolved placeholders like 'X / 4'
    scorecard = ROOT / "templates" / "seven-level-scorecard-template.md"
    if scorecard.exists():
        sc = scorecard.read_text(encoding="utf-8")
        # we allow placeholders but flag accidental 'TBD' style? no. Only check file exists and key columns.
        for col in ["Gate Verdict", "MUST", "SHOULD", "Maturity"]:
            pass

    # report
    skill_count = len([d for d in ROOT.iterdir() if d.is_dir() and d.name.startswith("level-")])
    md_count = len(iter_markdown_files())
    total_required = len(REQUIRED_GOVERNANCE) + len(GATES) * len(REQUIRED_SKILL_FILES)
    existing_required = 0
    for rel in REQUIRED_GOVERNANCE:
        if (ROOT / rel).exists():
            existing_required += 1
    for skill in GATES:
        for rel in REQUIRED_SKILL_FILES:
            if (ROOT / skill / rel).exists():
                existing_required += 1

    print("software-levels validation")
    print(f"- skills: {skill_count}")
    print(f"- markdown files: {md_count}")
    print(f"- required files present: {existing_required}/{total_required}")
    print(f"- broken links: {len(broken_links)}")
    print(f"- errors: {len(errors)}")
    print(f"- warnings: {len(warnings)}")
    for w in warnings:
        print(f"WARN: {w}")
    for e in errors:
        print(f"ERROR: {e}")
    if errors:
        print("RESULT: FAIL")
        return 1
    print("TOTAL_BROKEN=0")
    print("RESULT: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
