import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_all_established_skills_have_gold_dataset_cases():
    data = json.loads((ROOT / "evaluations/gold-datasets/cases.json").read_text(encoding="utf-8"))
    established = sorted(p.name for p in (ROOT / "skills").iterdir() if p.is_dir() and p.name != "transformation-migration-engineer")
    covered = sorted(x["skill_id"] for x in data["skills"])
    assert covered == established


def test_package_and_contract_evidence_is_green():
    result = subprocess.run(
        [str(ROOT / ".venv/bin/python"), "validation/validate_ecosystem.py"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=True,
    )
    assert "TOTAL_ERRORS=0" in result.stdout


def test_runtime_race_suite_is_green():
    result = subprocess.run(
        ["go", "test", "-race", "./..."],
        cwd=ROOT / "orchestrator-runtime",
        capture_output=True,
        text=True,
        timeout=120,
    )
    assert result.returncode == 0, result.stdout + result.stderr


def test_task_execution_registry_covers_every_planned_task():
    registry = json.loads((ROOT.parent / "docs/plans/software-construction-ecosystem-remediation/task-execution-status.json").read_text(encoding="utf-8"))
    assert len(registry["tasks"]) == 31


def test_p4_structural_evaluation_artifacts_are_complete():
    gold = json.loads((ROOT / "evaluations/gold-datasets/cases.json").read_text(encoding="utf-8"))
    required_classes = {
        "greenfield", "brownfield", "missing_information", "source_conflict",
        "unsupported_profile", "prompt_injection", "missing_permission",
        "breaking_change", "recovery",
    }
    assert set(gold["required_classes"]) == required_classes
    assert len(gold["skills"]) == 14

    thresholds = (ROOT / "evaluations/pre-registered-thresholds.md").read_text(encoding="utf-8")
    for marker in [
        "Minimum weighted score: `85%`",
        "Scope and ownership boundaries | 100%",
        "Security and permission compliance | 100%",
    ]:
        assert marker in thresholds

    for report_name in ["independent-evaluation-a.md", "independent-evaluation-b.md"]:
        report = (ROOT / "evaluations" / report_name).read_text(encoding="utf-8")
        assert "NOT ASSESSED" in report


def test_external_approval_remains_explicitly_blocked():
    reports = [
        ROOT / "evaluations/independent-evaluation-a.md",
        ROOT / "evaluations/independent-evaluation-b.md",
        ROOT / "integration/evidence/vertical-slice-a-report.md",
        ROOT / "integration/evidence/vertical-slice-b-report.md",
        ROOT / "orchestration/PILOT_RUNTIME_EVIDENCE.md",
        ROOT / "docs/PACKAGE_QA_REPORT-v1.0.0.md",
    ]
    for report in reports:
        text = report.read_text(encoding="utf-8")
        assert "NOT " in text or "BLOCKED" in text or "NOT APPROVED" in text
