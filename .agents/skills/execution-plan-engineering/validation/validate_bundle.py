#!/usr/bin/env python3
"""Check cross-file consistency for the Execution Plan Engineering skill bundle."""
from __future__ import annotations

import argparse
import ast
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def count_unit_tests(root: Path) -> int:
    """Count unit test methods across validation/test_*.py deterministically via AST."""
    total = 0
    val_dir = root / "execution-plan-engineering" / "validation"
    for path in sorted(val_dir.glob("test_*.py")):
        tree = ast.parse(path.read_text(encoding="utf-8"))
        total += sum(
            1
            for node in ast.walk(tree)
            if isinstance(node, ast.FunctionDef) and node.name.startswith("test_")
        )
    return total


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
        "execution-plan-engineering/templates/handoff-contract.schema.json",
        "execution-plan-engineering/templates/legacy/execution-plan-v1.0.0.schema.json",
        "execution-plan-engineering/templates/legacy/execution-plan-v1.1.0.schema.json",
        "execution-safety/templates/handoff-contract.json",
        "execution-plan-engineering/templates/risk-assessment-matrix.md",
        "execution-safety/templates/execution-gates.md",
        "execution-plan-engineering/templates/contracts/work-package.schema.json",
        "execution-plan-engineering/templates/contracts/execution-contract.schema.json",
        "execution-plan-engineering/templates/contracts/verification-contract.schema.json",
        "execution-plan-engineering/templates/contracts/verification-record.schema.json",
        "execution-plan-engineering/templates/contracts/execution-record.schema.json",
        "execution-plan-engineering/templates/contracts/adr.schema.json",
        "execution-plan-engineering/templates/contracts/work-package.example.json",
        "execution-plan-engineering/templates/contracts/execution-contract.example.json",
        "execution-plan-engineering/templates/contracts/verification-contract.example.json",
        "execution-plan-engineering/templates/contracts/execution-record.example.json",
        "execution-plan-engineering/templates/contracts/verification-record.example.json",
        "execution-plan-engineering/validation/test_v480_hardening.py",
        "execution-plan-engineering/validation/fixtures/evidence/test-report.txt",
        "execution-plan-engineering/validation/lifecycle_control.py",
        "execution-plan-engineering/validation/validate_contracts.py",
        "execution-plan-engineering/validation/validate_plan.py",
        "execution-plan-engineering/validation/validate_handoff.py",
        "execution-plan-engineering/validation/validate_bundle.py",
        "execution-plan-engineering/validation/test_contract_set.py",
        "execution-plan-engineering/validation/test_validate_plan.py",
        "execution-plan-engineering/validation/test_validate_handoff.py",
        "execution-plan-engineering/validation/test_validate_bundle.py",
        "execution-plan-engineering/validation/test_migrate_manifest.py",
        "execution-plan-engineering/validation/skill-validation-suite.md",
        "execution-plan-engineering/validation/run_behavioral_qualification.py",
        "execution-plan-engineering/validation/fixtures/valid-minimal-plan.json",
        "execution-plan-engineering/validation/fixtures/valid-handoff.json",
        "execution-plan-engineering/requirements.txt",
        "RELEASE-QUALIFICATION-REPORT.md",
        "REMEDIATION-MATRIX-v4.8.0.md",
        "qualification-evidence/v4.8.0-local/LOCAL-QUALIFICATION-RESULTS.md",
        "qualification-evidence/controlled-role-simulation/scenario-results.json",
        "qualification-evidence/controlled-role-simulation/scenario-results.csv",
        "qualification-evidence/controlled-role-simulation/BEHAVIORAL-QUALIFICATION-RESULTS.md",
        "qualification-evidence/controlled-role-simulation/scenario-evidence/PE-01/result.json",
    ]
    for relative in required_files:
        if not (root / relative).is_file():
            errors.append(f"missing required file: {relative}")

    if errors:
        return errors

    # The release carries an auditable, controlled qualification record for all 70 scenarios.
    try:
        qualification_path = root / "qualification-evidence/controlled-role-simulation/scenario-results.json"
        qualification = json.loads(qualification_path.read_text(encoding="utf-8"))
        scenarios = qualification.get("scenarios", [])
        expected_ids = (
            {f"PE-{index:02d}" for index in range(1, 44)}
            | {f"ES-{index:02d}" for index in range(1, 25)}
            | {f"INT-{index:02d}" for index in range(1, 4)}
        )
        actual_ids = {item.get("test_id") for item in scenarios if isinstance(item, dict)}
        counts = qualification.get("counts", {})
        if len(scenarios) != 70 or actual_ids != expected_ids:
            errors.append("controlled qualification must contain each PE-01..PE-43, ES-01..ES-24, and INT-01..INT-03 scenario exactly once")
        if counts.get("PASS") != 70 or counts.get("FAIL") != 0:
            errors.append("controlled qualification must record 70 PASS and 0 FAIL results")
        if any(item.get("status") != "PASS" for item in scenarios if isinstance(item, dict)):
            errors.append("controlled qualification contains a non-PASS scenario")
        if any(item.get("mode") != "ROLE_SIMULATION+TOOL_VERIFICATION" for item in scenarios if isinstance(item, dict)):
            errors.append("controlled qualification mode must be declared as ROLE_SIMULATION+TOOL_VERIFICATION")
        evidence_root = root / "qualification-evidence/controlled-role-simulation"
        release_report = (root / "RELEASE-QUALIFICATION-REPORT.md").read_text(encoding="utf-8")
        # Historical controlled-run artifacts may remain in the package, but the
        # current release report must not inherit their qualification status.
        for required_statement in [
            "Independent agent-host qualification: `NOT_ASSESSED`",
            "Production operational sign-off: `NOT_GRANTED`",
        ]:
            if required_statement not in release_report:
                errors.append(f"release qualification report must explicitly state: {required_statement}")
        if "INDEPENDENT_AGENT_HOST_QUALIFICATION = PASS" in release_report or "PRODUCTION_OPERATIONAL_SIGNOFF = GRANTED" in release_report:
            errors.append("current release report must not claim inherited agent-host or production sign-off")
        actual_unit_tests = count_unit_tests(root)
        match = re.search(r"Automated unit qualification:\s*PASS\s*\((\d+)/(\d+)\)", release_report)
        if match and (int(match.group(1)) != actual_unit_tests or int(match.group(2)) != actual_unit_tests):
            reported = f"{match.group(1)}/{match.group(2)}"
            errors.append(f"release qualification report unit test count ({reported}) does not match actual discovered tests ({actual_unit_tests}/{actual_unit_tests})")
        if not match and "Full regression suite: must be run" not in release_report:
            errors.append("release report must either record an exact test count or explicitly mark the full suite NOT_RUN")
        for item in scenarios:
            if not isinstance(item, dict):
                continue
            test_id = item.get("test_id")
            repo = item.get("repo")
            if not isinstance(repo, str) or not (evidence_root / repo).is_dir():
                errors.append(f"controlled qualification scenario {test_id} has no sample repository evidence")
            result_file = evidence_root / "scenario-evidence" / str(test_id) / "result.json"
            if not result_file.is_file():
                errors.append(f"controlled qualification scenario {test_id} has no per-scenario result artifact")
    except (OSError, json.JSONDecodeError, AttributeError, TypeError) as exc:
        errors.append(f"cannot load controlled qualification record: {exc}")

    try:
        primary = frontmatter(root / "execution-plan-engineering/SKILL.md")
        safety = frontmatter(root / "execution-safety/SKILL.md")
    except (OSError, ValueError) as exc:
        return [str(exc)]

    if primary.get("name") != "execution-plan-engineering":
        errors.append("primary skill frontmatter name must be execution-plan-engineering")
    if safety.get("name") != "execution-safety":
        errors.append("supporting skill frontmatter name must be execution-safety")
    if primary.get("version") != "4.8.0" or safety.get("version") != "4.8.0":
        errors.append("both skills must declare version 4.8.0")

    handoff_version = "2.2.0"
    if primary.get("handoff_schema_version") != handoff_version or safety.get("handoff_schema_version") != handoff_version:
        errors.append("both skills must declare handoff_schema_version 2.2.0")
    if primary.get("plan_manifest_schema_version") != "2.0.0":
        errors.append("primary skill must declare plan_manifest_schema_version 2.0.0")

    try:
        handoff = json.loads((root / "execution-plan-engineering/templates/handoff-contract.json").read_text(encoding="utf-8"))
        safety_handoff = json.loads((root / "execution-safety/templates/handoff-contract.json").read_text(encoding="utf-8"))
        manifest_template = json.loads((root / "execution-plan-engineering/templates/plan-manifest.template.json").read_text(encoding="utf-8"))
        plan_schema = json.loads((root / "execution-plan-engineering/templates/execution-plan.schema.json").read_text(encoding="utf-8"))
        handoff_schema = json.loads((root / "execution-plan-engineering/templates/handoff-contract.schema.json").read_text(encoding="utf-8"))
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
    if plan_schema.get("$schema") != "https://json-schema.org/draft/2020-12/schema":
        errors.append("plan manifest schema must declare JSON Schema Draft 2020-12")
    if handoff_schema.get("$schema") != "https://json-schema.org/draft/2020-12/schema":
        errors.append("handoff schema must declare JSON Schema Draft 2020-12")
    if handoff_schema.get("properties", {}).get("schema_version", {}).get("const") != handoff_version:
        errors.append("handoff JSON Schema schema_version does not match skills")
    try:
        from jsonschema import Draft202012Validator, FormatChecker
        Draft202012Validator.check_schema(plan_schema)
        Draft202012Validator.check_schema(handoff_schema)
        plan_template_errors = sorted(
            Draft202012Validator(plan_schema, format_checker=FormatChecker()).iter_errors(manifest_template),
            key=lambda issue: (list(map(str, issue.absolute_path)), issue.message),
        )
        handoff_template_errors = sorted(
            Draft202012Validator(handoff_schema, format_checker=FormatChecker()).iter_errors(handoff),
            key=lambda issue: (list(map(str, issue.absolute_path)), issue.message),
        )
        for issue in plan_template_errors:
            location = ".".join(str(part) for part in issue.absolute_path) or "$"
            errors.append(f"manifest template violates execution-plan schema at {location}: {issue.message}")
        for issue in handoff_template_errors:
            location = ".".join(str(part) for part in issue.absolute_path) or "$"
            errors.append(f"handoff template violates handoff schema at {location}: {issue.message}")
    except ImportError:
        errors.append("jsonschema>=4.18,<5 is required; install execution-plan-engineering/requirements.txt")
    except Exception as exc:
        errors.append(f"invalid JSON Schema contract or template: {exc}")

    readme_path = root / "README.md"
    if readme_path.is_file():
        readme = readme_path.read_text(encoding="utf-8")
        for required_reference in ["execution-plan-engineering/SKILL.md", "execution-safety/SKILL.md", "execution-plan-engineering/validation/validate_plan.py", "execution-plan-engineering/validation/run_behavioral_qualification.py", "execution-plan-engineering/templates/contracts/execution-record.schema.json", "execution-plan-engineering/validation/lifecycle_control.py"]:
            if required_reference not in readme:
                errors.append(f"README is missing reference to {required_reference}")

    primary_text = (root / "execution-plan-engineering/SKILL.md").read_text(encoding="utf-8")
    safety_text = (root / "execution-safety/SKILL.md").read_text(encoding="utf-8")
    if "execution-safety" not in primary_text:
        errors.append("primary skill must identify execution-safety as the execution-safety companion")
    if "execution-plan-engineering" not in safety_text:
        errors.append("execution-safety must hand back to execution-plan-engineering")
    if "schema_version: \"2.2.0\"" not in safety_text:
        errors.append("execution-safety handoff instructions must reference schema_version 2.2.0")
    if "validate_handoff.py" not in primary_text or "validate_handoff.py" not in safety_text:
        errors.append("both skills must require validate_handoff.py for inter-skill handoff validation")
    if "risk-assessment-matrix.md" not in primary_text or "risk-assessment-matrix.md" not in safety_text:
        errors.append("both skills must reference the shared calibrated risk matrix")
    if "evidence_registry" not in primary_text:
        errors.append("primary skill must define the evidence_registry as the authoritative plan evidence index")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--verify-reproducibility",
        action="store_true",
        help="also re-run controlled behavioral qualification and compare against recorded results",
    )
    args = parser.parse_args()
    errors = check_bundle()
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        print(f"FAILED: {len(errors)} bundle consistency error(s)")
        return 1
    print("PASS: bundle structure, skill metadata, and contract versions are consistent")
    if args.verify_reproducibility:
        from validate_reproducibility import verify_reproducibility
        ok, report = verify_reproducibility(ROOT)
        if not ok:
            print(f"FAILED: reproducibility verification failed: {report['layers']}")
            return 1
        print("PASS: reproducibility verification matched 70/70 recorded results")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
