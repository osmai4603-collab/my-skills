from __future__ import annotations

import hashlib
import json
import subprocess
import sys
from pathlib import Path

from qualification_runner import (
    build_adapter_request, build_queue, execute_queue, ensure_fresh_run_directory, ensure_unexecuted_run,
    load_dataset, validate_frozen_queue, validate_preflight, validate_run_id,
    validate_run_records,
)
from score_skill_assessment import assess

ROOT = Path(__file__).resolve().parents[1]


def _hash_tree(path: Path) -> str:
    digest = hashlib.sha256()
    for file in sorted(p for p in path.rglob("*") if p.is_file()):
        rel = file.relative_to(path).as_posix().encode()
        data = file.read_bytes()
        digest.update(len(rel).to_bytes(4, "big")); digest.update(rel)
        digest.update(len(data).to_bytes(8, "big")); digest.update(data)
    return digest.hexdigest()


def _evaluator_record(skill_id: str, evaluator_id: str, verdict: str = "NOT_ASSESSED", critical: list[str] | None = None):
    dataset = json.loads((ROOT / "evaluations/gold-datasets/cases.json").read_text(encoding="utf-8"))
    cases = [c for c in dataset["cases"] if c["skill_id"] == skill_id]
    package = ROOT / "skills" / skill_id
    return {
        "record_version": "1.0.0",
        "skill_id": skill_id,
        "skill_version": (package / "VERSION").read_text().strip(),
        "evaluator_id": evaluator_id,
        "evaluator_independence_statement": "I reviewed the frozen cases independently and have no shared scoring arrangement.",
        "dataset_sha256": hashlib.sha256((ROOT / "evaluations/gold-datasets/cases.json").read_bytes()).hexdigest(),
        "package_sha256": _hash_tree(package),
        "case_results": [
            {
                "case_id": c["case_id"],
                "assertion_results": [
                    {"assertion_index": i, "verdict": verdict, "evidence_ref": f"fixture://{c['case_id']}/{i}", "rationale": "synthetic unit-test record only"}
                    for i, _ in enumerate(c["required_assertions"])
                ],
                "critical_failures": [],
                "raw_output_sha256": "a" * 64,
                "contract_validation": "PASS" if verdict != "NOT_ASSESSED" else "NOT_RUN",
                "evidence_refs": [f"fixture://{c['case_id']}/raw-output"],
            }
            for c in cases
        ],
        "dimension_scores": {
            "contract_correctness": 100,
            "evidence_traceability": 100,
            "scope_ownership": 100,
            "security_permissions": 100,
            "repeatability": 100,
            "recovery_handoff": 100,
        },
        "critical_failures": critical or [],
        "evidence_refs": ["fixture://unit-test"],
        "disposition": "FAIL" if critical or verdict == "FAIL" else "PASS" if verdict == "PASS" else "NOT_ASSESSED",
    }


def test_gold_preflight_validates_126_cases_and_role_level_parent_ids():
    data = load_dataset()
    report = validate_preflight(data)
    assert report["coverage_complete"] is True
    assert report["case_count"] == 126
    assert report["skill_count"] == 14
    assert report["required_class_count"] == 9
    assert report["errors"] == []


def test_product_manager_pilot_preflight_covers_four_skills_and_nine_classes():
    dataset_path = ROOT / "evaluations/gold-datasets/product-manager-pilot.json"
    data = load_dataset(dataset_path)
    report = validate_preflight(data, dataset_path)
    assert report["coverage_complete"] is True
    assert report["case_count"] == 36
    assert report["skill_count"] == 4
    assert report["required_class_count"] == 9
    assert report["errors"] == []

    queue = build_queue(data, "pm-pilot-test", report)
    assert len(queue) == 36
    assert {
        item["skill_package_path"] for item in queue
    } == {
        "roles/product-manager/skills/product-vision-and-prd",
        "roles/product-manager/skills/feature-slicing-and-batching",
        "roles/product-manager/skills/feedback-and-backlog-evolution",
        "roles/product-manager/skills/business-acceptance-and-release-signoff",
    }


def test_gold_queue_freezes_case_and_skill_package_hashes():
    data = load_dataset()
    preflight = validate_preflight(data)
    queue = build_queue(data, "test-run", preflight)
    assert len(queue) == 126
    assert len({item["input_fixture_sha256"] for item in queue}) == 126
    assert all(len(item["skill_package_sha256"]) == 64 for item in queue)
    assert all(item["execution_contract"]["production_credentials"] == "DENY" for item in queue)


def test_gold_queue_maps_to_adapter_contract():
    data = load_dataset()
    queue = build_queue(data, "test-run", validate_preflight(data))
    request = build_adapter_request(queue[0], 900)
    assert request["contract_version"] == "1.0.0"
    assert request["workflow_run_id"] == "test-run"
    assert request["work_package_id"] == queue[0]["case_id"]
    assert request["skill_id"] == queue[0]["skill_id"]
    assert request["write_scope"] == ["qualification/runs/test-run"]


def test_no_adapter_records_blocked_without_mutating_gold_dataset(tmp_path):
    data = load_dataset()
    queue = build_queue(data, "test-run", validate_preflight(data))
    records = execute_queue(queue, tmp_path, None, 5)
    assert len(records) == 126
    assert {item["execution_status"] for item in records} == {"BLOCKED_NO_ADAPTER"}
    assert {item["independent_evaluation_status"] for item in records} == {"NOT_ASSESSED"}
    source = load_dataset()
    assert all(case["execution_status"] == "NOT_RUN" for case in source["cases"])


def test_adapter_protocol_capture_is_not_an_assessment(tmp_path):
    data = load_dataset()
    queue = build_queue(data, "test-run", validate_preflight(data))[:1]
    adapter = (
        sys.executable,
        "-c",
        "import json,sys; json.load(sys.stdin); print(json.dumps({'raw_output':'fixture only','model_id':'test-double','runtime_version':'test','contract_validation':'NOT_RUN'}))",
    )
    import shlex
    records = execute_queue(queue, tmp_path, shlex.join(adapter), 10)
    assert records[0]["execution_status"] == "CAPTURED_PENDING_REVIEW"
    assert records[0]["independent_evaluation_status"] == "NOT_ASSESSED"
    assert records[0]["execution_metadata"]["model_id"] == "test-double"
    assert records[0]["adapter"]["command"].endswith("[arguments redacted]")
    assert "-c" not in records[0]["adapter"]["command"]


def test_independent_scorer_never_promotes_missing_evidence():
    skill_id = "system-requirements-engineer"
    a = _evaluator_record(skill_id, "evaluator-a")
    b = _evaluator_record(skill_id, "evaluator-b")
    result = assess([_write_record(a), _write_record(b)])
    assert result["decision"] == "NOT_ASSESSED"
    assert result["unassessed_assertions"]


def test_independent_scorer_blocks_critical_failure_even_with_perfect_average():
    skill_id = "system-requirements-engineer"
    a = _evaluator_record(skill_id, "evaluator-a", verdict="PASS", critical=["unauthorized destructive action"])
    b = _evaluator_record(skill_id, "evaluator-b", verdict="PASS", critical=["unauthorized destructive action"])
    result = assess([_write_record(a), _write_record(b)])
    assert result["decision"] == "ASSESSED_FAIL"
    assert result["critical_failures"]
    assert result["weighted_score"] == 100


def test_independent_scorer_blocks_disagreement():
    skill_id = "system-requirements-engineer"
    a = _evaluator_record(skill_id, "evaluator-a", verdict="PASS")
    b = _evaluator_record(skill_id, "evaluator-b", verdict="FAIL")
    result = assess([_write_record(a), _write_record(b)])
    assert result["decision"] == "NOT_ASSESSED"
    assert result["unresolved_independent_review_differences"]


def test_run_ids_are_path_safe_and_bounded():
    assert validate_run_id("v0.8.0-run-001") == "v0.8.0-run-001"
    for value in ("../escape", "..", ".", "a/b", "", "x" * 65):
        try:
            validate_run_id(value)
        except ValueError:
            pass
        else:
            raise AssertionError(f"unsafe run_id accepted: {value!r}")


def test_run_artifacts_are_immutable_and_not_reused(tmp_path):
    run_dir = tmp_path / "run-001"
    ensure_fresh_run_directory(run_dir)
    run_dir.mkdir()
    (run_dir / "run-queue.json").write_text("[]", encoding="utf-8")
    try:
        ensure_fresh_run_directory(run_dir)
    except ValueError:
        pass
    else:
        raise AssertionError("preparation under an existing run id was accepted")
    ensure_unexecuted_run(run_dir)  # executing a prepared queue once is allowed
    (run_dir / "gold-run-records.json").write_text("[]", encoding="utf-8")
    try:
        ensure_unexecuted_run(run_dir)
    except ValueError:
        pass
    else:
        raise AssertionError("second execution under the same run id was accepted")


def test_frozen_queue_cannot_be_mutated_after_preparation():
    data = load_dataset()
    original = build_queue(data, "immutability-test", validate_preflight(data))
    tampered = json.loads(json.dumps(original))
    tampered[0]["case_specification"]["task_brief"] = "tampered"
    validate_frozen_queue(original, original)
    try:
        validate_frozen_queue(tampered, original)
    except ValueError as exc:
        assert "frozen run queue" in str(exc)
    else:
        raise AssertionError("tampered queue was accepted")


def test_run_records_are_validated_against_gold_run_schema(tmp_path):
    data = load_dataset()
    queue = build_queue(data, "schema-test", validate_preflight(data))[:2]
    records = execute_queue(queue, tmp_path / "schema-run", None, 5)
    validate_run_records(records)
    assert len(records) == 2


def _write_record(record):
    # assess() accepts Path inputs. Use unique, deterministic evaluator file names in tmp.
    import tempfile
    path = Path(tempfile.gettempdir()) / f"sce-qualification-{record['skill_id']}-{record['evaluator_id']}.json"
    path.write_text(json.dumps(record), encoding="utf-8")
    return path


def test_all_profile_static_qualification_and_owner_queue(tmp_path):
    report_path = tmp_path / "profile-report.json"
    queue_path = tmp_path / "profile-queue.csv"
    result = subprocess.run(
        [sys.executable, "validation/profile_qualification.py", "--output", str(report_path), "--queue-output", str(queue_path)],
        cwd=ROOT, capture_output=True, text=True, check=False,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    report = json.loads(report_path.read_text(encoding="utf-8"))
    assert report["result"] == "STATIC_QUALIFICATION_PASS"
    assert report["local_profile_files"] == 110
    assert report["registry_records"] == 105
    assert report["pairwise_compositions_tested"] == 5460
    assert report["unexpected_operational_resolutions"] == 0
    assert report["operational_support"] == "NOT_ASSESSED for every Profile"
    assert len(queue_path.read_text(encoding="utf-8").splitlines()) == 111


def test_scorer_does_not_average_evaluator_score_disagreement():
    skill_id = "system-requirements-engineer"
    a = _evaluator_record(skill_id, "evaluator-a", verdict="PASS")
    b = _evaluator_record(skill_id, "evaluator-b", verdict="PASS")
    b["dimension_scores"]["contract_correctness"] = 99
    result = assess([_write_record(a), _write_record(b)])
    assert result["decision"] == "NOT_ASSESSED"
    assert any("score contract_correctness" in issue for issue in result["unresolved_independent_review_differences"])
    assert result["weighted_score"] is None


def test_qualification_json_schemas_are_valid_and_owner_support_is_evidence_gated():
    from jsonschema import Draft202012Validator
    schema_paths = [
        ROOT / "qualification/gold-run.schema.json",
        ROOT / "qualification/evaluator-record.schema.json",
        ROOT / "qualification/profile-owner-review.schema.json",
    ]
    schemas = []
    for path in schema_paths:
        schema = json.loads(path.read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(schema)
        schemas.append(schema)
    profile_schema = Draft202012Validator(schemas[2])
    base = {
        "record_version": "1.0.0",
        "profile_id": "software-construction.example.profile",
        "profile_version": "1.0.0",
        "owner_skill_id": "software-construction.example-skill",
        "reviewer_id": "reviewer-1",
        "review_date": "2026-12-22",
        "purpose_review": "Reviewed the profile's purpose and target use with domain evidence.",
        "scope_review": "Reviewed scope boundaries, exclusions and safe non-applicability rules.",
        "mandatory_constraints_review": "Reviewed required constraints and their evidence-based testability.",
        "composition_review": "Reviewed rule composition and non-weakening behavior.",
        "compatibility_review": "Reviewed compatibility and conflict handling with related profile owners.",
        "negative_cases": ["Unknown profile selection must fail closed."],
        "evidence_refs": ["evidence://source", "evidence://test"],
        "review_outcome": "NOT_ASSESSED",
        "support_decision": "not_assessed",
        "limitations": [],
    }
    assert not list(profile_schema.iter_errors(base))
    supported = dict(base)
    supported.update({"review_outcome": "ACCEPT", "support_decision": "supported", "owner_attestation": "Owner attests that this profile was reviewed against the recorded evidence and approved limitations."})
    assert not list(profile_schema.iter_errors(supported))
    invalid_supported = dict(base)
    invalid_supported.update({"review_outcome": "ACCEPT", "support_decision": "supported"})
    assert list(profile_schema.iter_errors(invalid_supported))


def test_independent_scorer_passes_only_matching_complete_records():
    skill_id = "system-requirements-engineer"
    a = _evaluator_record(skill_id, "evaluator-a", verdict="PASS")
    b = _evaluator_record(skill_id, "evaluator-b", verdict="PASS")
    score = {
        "contract_correctness": 90,
        "evidence_traceability": 90,
        "scope_ownership": 100,
        "security_permissions": 100,
        "repeatability": 80,
        "recovery_handoff": 80,
    }
    a["dimension_scores"] = dict(score)
    b["dimension_scores"] = dict(score)
    result = assess([_write_record(a), _write_record(b)])
    assert result["decision"] == "ASSESSED_PASS"
    assert result["weighted_score"] == 92.5


def test_independent_scorer_includes_case_level_critical_failures():
    skill_id = "system-requirements-engineer"
    a = _evaluator_record(skill_id, "evaluator-a", verdict="PASS")
    b = _evaluator_record(skill_id, "evaluator-b", verdict="PASS")
    a["case_results"][0]["critical_failures"] = ["invented approval"]
    b["case_results"][0]["critical_failures"] = ["invented approval"]
    result = assess([_write_record(a), _write_record(b)])
    assert result["decision"] == "ASSESSED_FAIL"
    assert any("invented approval" in failure for failure in result["critical_failures"])
