#!/usr/bin/env python3
"""Structural checks for the usability-heuristics-auditor skill package."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
errors: list[str] = []


def require(condition: bool, message: str) -> None:
    if not condition:
        errors.append(message)


skill = ROOT / "SKILL.md"
require(skill.is_file(), "Missing SKILL.md")
text = skill.read_text(encoding="utf-8") if skill.is_file() else ""

# Front matter sanity checks.
require(text.startswith("---\n"), "SKILL.md must start with YAML front matter")
front = text.split("---", 2)[1] if text.startswith("---\n") and text.count("---") >= 2 else ""
for field in ("name: usability-heuristics-auditor", "version: 2.0.0", "description:"):
    require(field in front, f"Missing front-matter field/value: {field}")

# Required structural files.
required = [
    "README.md", "CHANGELOG.md",
    "references/audit-checklist.md",
    "references/audit-method-by-source.md",
    "references/audit-coverage-model.md",
    "references/evidence-standard.md",
    "references/severity-priority-model.md",
    "references/ui-state-guidelines.md",
    "references/accessibility-boundaries.md",
    "templates/coverage-registry.md",
    "templates/finding-template.md",
    "templates/audit-report.md",
    "templates/remediation-plan.md",
    "qa/quality-gates.md", "qa/calibration-cases.md", "qa/validation-report.md",
]
for item in required:
    require((ROOT / item).is_file(), f"Missing required file: {item}")

# Ensure all ten heuristic guides exist and identify themselves correctly.
for i in range(1, 11):
    path = ROOT / f"references/nng-heuristics/heuristic-{i:02d}.md"
    require(path.is_file(), f"Missing heuristic guide: {path.relative_to(ROOT)}")
    if path.is_file():
        guide = path.read_text(encoding="utf-8")
        require(re.search(rf"^# H{i}\b", guide, re.M) is not None,
                f"Heuristic guide {i} has incorrect/missing H{i} heading")
        require("أسئلة الفحص" in guide and "توثيق الحكم" in guide,
                f"Heuristic guide {i} lacks checklist or assessment instructions")

# Check local Markdown links. External URLs and anchors are not filesystem links.
for md in ROOT.rglob("*.md"):
    content = md.read_text(encoding="utf-8")
    for target in re.findall(r"\[[^\]]*\]\(([^)]+)\)", content):
        target = target.strip().split("#", 1)[0]
        if not target or re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*://", target):
            continue
        if target.startswith("mailto:"):
            continue
        resolved = (md.parent / target).resolve()
        require(resolved.exists(), f"Broken local link in {md.relative_to(ROOT)}: {target}")

# Guardrails that must remain explicit in the orchestrating skill.
for phrase in (
    "H1 إلى H10", "Not Observable", "Blocked", "Severity", "Priority",
    "Evidence Completeness", "Assessment Coverage", "لا تعدّل المنتج",
    "إعادة التحقق من الإصلاحات", "بديلاً عن N/A", "لا تستبعد وحدة بسبب وجود مبدأ أو حالة N/A",
):
    require(phrase in text, f"Missing required operational guardrail in SKILL.md: {phrase}")

# Explicitly require rejection of the former universal 300ms loading threshold.
require("لا تستخدم زمناً ثابتاً مثل 300ms كحد عالمي إلزامي" in text,
        "SKILL.md must explicitly reject a universal 300ms threshold")

if errors:
    print("VALIDATION FAILED")
    for err in errors:
        print(f"- {err}")
    sys.exit(1)

print("VALIDATION PASSED")
print(f"Skill: {ROOT.name}")
print(f"Markdown files: {len(list(ROOT.rglob('*.md')))}")
print(f"Heuristic guides: 10/10")
print("Local links: valid")
print("Core guardrails: present")
