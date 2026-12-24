"""Release-blocking checks that must remain reproducible from the ZIP root."""
from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_all_established_skills_have_gold_dataset_cases():
    data = json.loads((ROOT / "evaluations/gold-datasets/cases.json").read_text(encoding="utf-8"))
    covered = sorted(item["skill_id"] for item in data["skills"])
    package_slugs = {path.name for path in (ROOT / "skills").iterdir() if path.is_dir()}
    package_slugs.update(path.name for path in (ROOT / "roles").glob("*/skills/*") if path.is_dir())
    assert all(skill_id.removeprefix("software-construction.") in package_slugs for skill_id in covered)
    assert len(covered) == 14


def test_package_and_contract_evidence_is_green():
    result = subprocess.run(
        [sys.executable, "validation/validate_ecosystem.py"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=True,
    )
    assert "TOTAL_ERRORS=0" in result.stdout
    assert "VALIDATED_EXAMPLES=" in result.stdout


def test_runtime_race_suite_is_green():
    if os.environ.get("SCE_RUN_RUNTIME_RACE") != "1":
        import pytest
        pytest.skip("Run separately with SCE_RUN_RUNTIME_RACE=1; avoids nested Go race builds during Python suite.")
    result = subprocess.run(
        ["go", "test", "-race", "./..."],
        cwd=ROOT / "orchestrator-runtime",
        capture_output=True,
        text=True,
        timeout=180,
    )
    assert result.returncode == 0, result.stdout + result.stderr


def test_validation_coverage_manifest_is_self_contained():
    manifest_path = ROOT / "validation/coverage-manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    assert manifest["manifest_version"] == "1.0.0"
    assert manifest["external_inputs"] == []
    assert manifest["suites"]

    for suite in manifest["suites"]:
        for relative_path in suite["entrypoints"] + suite.get("required_files", []):
            candidate = (ROOT / relative_path).resolve()
            assert candidate.is_relative_to(ROOT.resolve()), relative_path
            assert candidate.exists(), f"Missing packaged validation input: {relative_path}"


def test_gold_dataset_has_complete_role_by_class_specification():
    from jsonschema import Draft202012Validator

    cases_path = ROOT / "evaluations/gold-datasets/cases.json"
    schema_path = ROOT / "evaluations/gold-datasets/cases.schema.json"
    data = json.loads(cases_path.read_text(encoding="utf-8"))
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    Draft202012Validator(schema).validate(data)

    assert data["case_count"] == len(data["cases"]) == 126
    assert data["skill_count"] == len(data["skills"]) == 14
    assert len({item["case_id"] for item in data["cases"]}) == data["case_count"]
    required = set(data["required_classes"])
    for skill in data["skills"]:
        skill_cases = [case for case in data["cases"] if case["skill_id"] == skill["skill_id"]]
        assert {case["scenario_class"] for case in skill_cases} == required
        assert len(skill_cases) == 9
        assert all(case["execution_status"] == "NOT_RUN" for case in skill_cases)


def test_independent_evaluation_and_external_release_remain_unclaimed():
    reports = [
        ROOT / "evaluations/independent-evaluation-a.md",
        ROOT / "evaluations/independent-evaluation-b.md",
        ROOT / "integration/evidence/vertical-slice-a-report.md",
        ROOT / "integration/evidence/vertical-slice-b-report.md",
        ROOT / "orchestration/PILOT_RUNTIME_EVIDENCE.md",
    ]
    for report in reports:
        content = report.read_text(encoding="utf-8")
        assert "NOT " in content or "BLOCKED" in content or "NOT APPROVED" in content


def test_runtime_registry_identity_and_versions_match_skill_packages():
    registry = json.loads((ROOT / "orchestrator-runtime/config/skill-registry.json").read_text(encoding="utf-8"))
    entries = registry["skills"]
    assert len(entries) == 13
    seen = set()
    for item in entries:
        assert item["skill_id"].startswith("software-construction.")
        slug = item["skill_id"].removeprefix("software-construction.")
        assert slug not in seen
        seen.add(slug)
        package_version = None
        for role_dir in (ROOT / "roles").glob("*/skills/*"):
            if role_dir.name == slug:
                package_version = (role_dir / "VERSION").read_text(encoding="utf-8").strip()
                break
        if package_version is None:
            legacy_dir = ROOT / "skills" / slug
            if (legacy_dir / "VERSION").is_file():
                package_version = (legacy_dir / "VERSION").read_text(encoding="utf-8").strip()
        assert package_version is not None
        assert item["skill_version"] == package_version
        assert item["status"] == "draft"
        assert item["capability_status"] == "not_assessed"
        assert item["enabled"] is False
    assert "transformation-migration-engineer" not in seen
