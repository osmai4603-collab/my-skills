#!/usr/bin/env python3
"""Check cross-file consistency for the Execution Plan Engineering skill bundle."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def frontmatter(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        raise ValueError(f"missing YAML frontmatter: {path.relative_to(ROOT)}")
    block = text.split("---\n", 2)[1]
    data: dict[str, str] = {}
    for line in block.splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            data[key.strip()] = value.strip().strip('"').strip("'")
    return data


def check_bundle(root: Path = ROOT) -> list[str]:
    errors: list[str] = []
    required_files = [
        "execution-plan-engineering/SKILL.md",
        "execution-safety/SKILL.md",
        "execution-plan-engineering/templates/execution-plan.md",
        "execution-plan-engineering/templates/plan-manifest.template.json",
        "execution-plan-engineering/templates/execution-plan.schema.json",
        "execution-plan-engineering/templates/handoff-contract.json",
        "execution-safety/templates/handoff-contract.json",
        "execution-safety/templates/execution-gates.md",
        "execution-plan-engineering/validation/validate_plan.py",
        "execution-plan-engineering/validation/validate_bundle.py",
        "execution-plan-engineering/validation/test_validate_plan.py",
        "execution-plan-engineering/validation/test_validate_bundle.py",
        "execution-plan-engineering/validation/skill-validation-suite.md",
        "execution-plan-engineering/validation/fixtures/valid-minimal-plan.json",
    ]
    for relative in required_files:
        if not (root / relative).is_file():
            errors.append(f"missing required file: {relative}")

    if errors:
        return errors

    try:
        primary = frontmatter(root / "execution-plan-engineering/SKILL.md")
        safety = frontmatter(root / "execution-safety/SKILL.md")
    except (OSError, ValueError) as exc:
        return [str(exc)]

    if primary.get("name") != "execution-plan-engineering":
        errors.append("primary skill frontmatter name must be execution-plan-engineering")
    if safety.get("name") != "execution-safety":
        errors.append("supporting skill frontmatter name must be execution-safety")
    if primary.get("version") != "3.0.0" or safety.get("version") != "3.0.0":
        errors.append("both skills must declare version 3.0.0")

    handoff_version = "2.0.0"
    if primary.get("handoff_schema_version") != handoff_version or safety.get("handoff_schema_version") != handoff_version:
        errors.append("both skills must declare handoff_schema_version 2.0.0")
    if primary.get("plan_manifest_schema_version") != "1.0.0":
        errors.append("primary skill must declare plan_manifest_schema_version 1.0.0")

    try:
        handoff = json.loads((root / "execution-plan-engineering/templates/handoff-contract.json").read_text(encoding="utf-8"))
        safety_handoff = json.loads((root / "execution-safety/templates/handoff-contract.json").read_text(encoding="utf-8"))
        manifest_template = json.loads((root / "execution-plan-engineering/templates/plan-manifest.template.json").read_text(encoding="utf-8"))
        plan_schema = json.loads((root / "execution-plan-engineering/templates/execution-plan.schema.json").read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        errors.append(f"invalid JSON contract/template: {exc}")
        return errors

    if handoff.get("schema_version") != handoff_version:
        errors.append("handoff JSON schema_version does not match skills")
    if handoff != safety_handoff:
        errors.append("the canonical and supporting-skill handoff contract copies differ")
    if manifest_template.get("schema_version") != primary.get("plan_manifest_schema_version"):
        errors.append("manifest template schema_version does not match primary skill")
    schema_const = plan_schema.get("properties", {}).get("schema_version", {}).get("const")
    if schema_const != manifest_template.get("schema_version"):
        errors.append("JSON Schema schema_version const does not match manifest template")

    readme_path = root / "README.md"
    if readme_path.is_file():
        readme = readme_path.read_text(encoding="utf-8")
        for required_reference in ["execution-plan-engineering/SKILL.md", "execution-safety/SKILL.md", "execution-plan-engineering/validation/validate_plan.py"]:
            if required_reference not in readme:
                errors.append(f"README is missing reference to {required_reference}")

    primary_text = (root / "execution-plan-engineering/SKILL.md").read_text(encoding="utf-8")
    safety_text = (root / "execution-safety/SKILL.md").read_text(encoding="utf-8")
    if "execution-safety" not in primary_text:
        errors.append("primary skill must identify execution-safety as the execution-safety companion")
    if "execution-plan-engineering" not in safety_text:
        errors.append("execution-safety must hand back to execution-plan-engineering")
    if "schema_version: \"2.0.0\"" not in safety_text:
        errors.append("execution-safety handoff instructions must reference schema_version 2.0.0")

    return errors


def main() -> int:
    errors = check_bundle()
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        print(f"FAILED: {len(errors)} bundle consistency error(s)")
        return 1
    print("PASS: bundle structure, skill metadata, and contract versions are consistent")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
