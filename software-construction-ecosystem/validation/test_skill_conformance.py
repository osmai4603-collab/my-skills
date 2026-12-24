"""Tests for the per-skill SKL-STD-001 conformance process.

All positive decision records constructed here are synthetic unit-test fixtures;
they are never written to conformance/assessments and are not skill assessments.
"""
from __future__ import annotations

import copy
import csv
import hashlib
import json
import re
from pathlib import Path

import pytest

import skill_conformance as sc

ROOT = Path(__file__).resolve().parents[1]
INV = json.loads((ROOT / "conformance/skill-inventory.json").read_text(encoding="utf-8"))
CAT = json.loads((ROOT / "conformance/catalog/controls.json").read_text(encoding="utf-8"))


def load_work_records():
    records = []
    for skill in INV["skills"]:
        path = ROOT / "conformance/assessments" / f"{skill['record_key']}.json"
        records.append((skill, json.loads(path.read_text(encoding="utf-8"))))
    return records


def test_inventory_contains_all_three_skill_families():
    counts = {}
    for skill in INV["skills"]:
        counts[skill["inventory_class"]] = counts.get(skill["inventory_class"], 0) + 1
    assert counts == {"ROLE_ATOMIC": 65, "LEGACY_COMPATIBILITY": 15, "QUALITY_GATE": 7}
    assert INV["skill_count"] == 87


def test_all_skill_ids_are_unique_and_semver_is_present():
    ids = [s["skill_id"] for s in INV["skills"]]
    assert len(ids) == len(set(ids)) == 87
    assert all(re.fullmatch(r"\d+\.\d+\.\d+", s["version"]) for s in INV["skills"])


def test_every_inventory_skill_source_exists_and_hash_matches():
    for skill in INV["skills"]:
        path = ROOT / skill["skill_file"]
        assert path.is_file(), skill["skill_id"]
        assert hashlib.sha256(path.read_bytes()).hexdigest() == skill["skill_sha256"], skill["skill_id"]


def test_all_skill_records_exist_and_have_47_control_rows():
    records = load_work_records()
    assert len(records) == 87
    assert all(len(record["controls"]) == 47 for _, record in records)


def test_all_baseline_decisions_remain_not_assessed():
    for skill, record in load_work_records():
        assert record["assessment_status"] == "NOT_ASSESSED", skill["skill_id"]
        assert record["decision"] is None, skill["skill_id"]
        assert sc.derive_decision(record)["status"] == "NOT_ASSESSED", skill["skill_id"]


def test_product_manager_pilot_batch_is_fail_closed():
    skills = [s for s in INV["skills"] if s.get("owner_role") == "product-manager"]
    assert len(skills) == 4
    total_not_assessed = 0
    total_blocked = 0
    for skill in skills:
        path = ROOT / "conformance/assessments" / f"{skill['record_key']}.json"
        record = json.loads(path.read_text(encoding="utf-8"))
        assert record["assessment_status"] == "NOT_ASSESSED"
        assert record["decision"] is None
        assert len(record["controls"]) == 47
        assert all(control["status"] != "COMPLIANT" for control in record["controls"])
        assert all(not control["evidence_refs"] for control in record["controls"])
        blocked = [control for control in record["controls"] if control["control_id"] == "SCL-008"]
        assert len(blocked) == 1
        assert blocked[0]["applicability"] == "APPLICABLE"
        assert blocked[0]["status"] == "BLOCKED"
        total_blocked += 1
        total_not_assessed += sum(control["status"] == "NOT_ASSESSED" for control in record["controls"])
    assert total_not_assessed == 184
    assert total_blocked == 4


def test_candidate_paths_are_never_promoted_to_verified_evidence():
    for skill, record in load_work_records():
        assert record["evidence_register"] == [], skill["skill_id"]
        assert all(x["evidence_state"] == "CANDIDATE_ONLY_NOT_VERIFIED" for x in record["candidate_evidence"])


def test_control_catalog_has_47_unique_stable_ids_and_references():
    controls = CAT["controls"]
    assert len(controls) == 47
    assert len({x["id"] for x in controls}) == 47
    assert all(x["refs"] and x["strength"] in {"MUST", "SHOULD"} for x in controls)
    assert {x["id"] for x in controls} == {f"SCL-{i:03d}" for i in range(1, 48)}


def test_matrix_has_exactly_4089_rows():
    with (ROOT / "conformance/skill-control-matrix.csv").open(encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.DictReader(stream))
    assert len(rows) == 87 * 47 == 4089
    assert len({(x["skill_id"], x["control_id"]) for x in rows}) == 4089


def test_product_manager_embedded_id_gaps_are_explicitly_reported():
    skills = [s for s in INV["skills"] if s.get("owner_role") == "product-manager"]
    missing = [s for s in skills if s["identity_consistency"] == "INDEX_AUTHORITATIVE_EMBEDDED_MISSING"]
    assert len(skills) == 4
    # Gap closed by phase 2.3: all PM atomic skills now embed canonical Skill IDs.
    assert len(missing) == 0
    assert all(s["embedded_skill_id"] for s in skills)


def test_quality_gate_local_ids_are_not_runtime_ids():
    qgs = [s for s in INV["skills"] if s["inventory_class"] == "QUALITY_GATE"]
    assert len(qgs) == 7
    assert all("local conformance registry ID; not a runtime identity" == s["identity_source"] for s in qgs)
    assert all(s["skill_id"].startswith("software-construction.quality-gate.") for s in qgs)


def test_archetype_aliases_are_candidates_not_silently_rewritten():
    aliases = [s for s in INV["skills"] if s["archetype_alignment"] == "NEEDS_OWNER_REVIEW"]
    assert aliases
    assert all(s["standard_archetype_candidate"] != "UNMAPPED" for s in aliases)
    assert all(s["primary_archetype"] != s["standard_archetype_candidate"] for s in aliases)


def test_generated_assessment_records_pass_schema_and_semantic_validator():
    for skill, record in load_work_records():
        assert sc.validate_assessment(record, CAT) == [], skill["skill_id"]


def test_compliant_control_without_verified_evidence_is_rejected():
    skill, record = load_work_records()[0]
    candidate = copy.deepcopy(record)
    control = candidate["controls"][0]
    control.update({"applicability": "APPLICABLE", "status": "COMPLIANT", "reviewer_id": "reviewer-a", "reviewed_at": "2026-12-23T00:00:00Z"})
    candidate["assessment_status"] = "NOT_ASSESSED"
    errors = sc.validate_assessment(candidate, CAT)
    assert any("COMPLIANT_WITHOUT_EVIDENCE" in e for e in errors)
    assert any("ASSESSMENT_STATUS_MISMATCH" in e for e in errors)


def test_non_applicability_requires_rationale_reviewer_and_date():
    _, record = load_work_records()[0]
    candidate = copy.deepcopy(record)
    candidate["controls"][0].update({"applicability": "NOT_APPLICABLE", "status": "NOT_APPLICABLE"})
    errors = sc.validate_assessment(candidate, CAT)
    assert any("NA_WITHOUT_APPROVED_RATIONALE" in e for e in errors)


def test_mandatory_gate_cannot_be_marked_not_applicable():
    _, record = load_work_records()[0]
    candidate = copy.deepcopy(record)
    gate = next(g for g in candidate["gates"] if g["gate_id"] == "G1")
    gate.update({"applicability": "NOT_APPLICABLE", "status": "NOT_APPLICABLE", "rationale": "test", "reviewer_id": "reviewer", "reviewed_at": "2026-12-23T00:00:00Z"})
    errors = sc.validate_assessment(candidate, CAT)
    assert "MANDATORY_GATE_CANNOT_BE_NA:G1" in errors


def test_should_deviation_does_not_become_must_non_compliance():
    _, record = load_work_records()[0]
    candidate = copy.deepcopy(record)
    should = next(c for c in candidate["controls"] if c["control_id"] == "SCL-041")
    should.update({"applicability": "APPLICABLE", "status": "NON_COMPLIANT"})
    result = sc.derive_decision(candidate)
    assert result["status"] == "PARTIALLY_COMPLIANT"
    must = next(c for c in candidate["controls"] if c["control_id"] == "SCL-001")
    must.update({"applicability": "APPLICABLE", "status": "NON_COMPLIANT"})
    assert sc.derive_decision(candidate)["status"] == "NON_COMPLIANT"


def test_synthetic_complete_record_exercises_positive_decision_path(tmp_path: Path):
    """Mechanics only: synthetic fixture is never a real skill verdict."""
    skill, template = load_work_records()[0]
    candidate = copy.deepcopy(template)
    evidence_file = tmp_path / "unit-test-evidence.txt"
    evidence_file.write_text("SYNTHETIC TEST FIXTURE - NOT AN ASSESSMENT EVIDENCE\n", encoding="utf-8")
    digest = hashlib.sha256(evidence_file.read_bytes()).hexdigest()
    control_ids = [c["id"] for c in CAT["controls"]]
    candidate["evidence_register"] = [{
        "evidence_id": "UNIT-TEST-EVIDENCE", "path": "unit-test-evidence.txt", "sha256": digest,
        "evidence_type": "SYNTHETIC_UNIT_TEST_FIXTURE", "control_refs": control_ids,
        "verification_status": "VERIFIED", "verified_by": "unit-test-only", "verified_at": "2026-12-23T00:00:00Z",
        "limitations": "Synthetic only; never use in an actual assessment."
    }]
    for control in candidate["controls"]:
        control.update({"applicability": "APPLICABLE", "status": "COMPLIANT", "evidence_refs": ["UNIT-TEST-EVIDENCE"], "reviewer_id": "unit-test-reviewer", "reviewed_at": "2026-12-23T00:00:00Z"})
    gate_roles = {"G1": "SKILL_ARCHITECT", "G2": "SKILL_ARCHITECT", "G3": "SKILL_IMPLEMENTER", "G4": "QA_REVIEWER", "G5": "ECOSYSTEM_MAINTAINER", "G6": "RELEASE_APPROVER"}
    for gate in candidate["gates"]:
        gate.update({"applicability": "APPLICABLE", "status": "PASS", "evidence_refs": ["UNIT-TEST-EVIDENCE"], "reviewer_id": f"unit-gate-{gate['gate_id']}", "reviewer_role": gate_roles[gate["gate_id"]], "reviewed_at": "2026-12-23T00:00:00Z"})
    candidate["reviews"]["domain_review"].update({"reviewer_id": "unit-domain", "reviewer_role": "DOMAIN_REVIEWER", "independent": True, "status": "PASS", "evidence_refs": ["UNIT-TEST-EVIDENCE"], "reviewed_at": "2026-12-23T00:00:00Z"})
    candidate["reviews"]["qa_review"].update({"reviewer_id": "unit-qa", "reviewer_role": "QA_REVIEWER", "independent": True, "status": "PASS", "evidence_refs": ["UNIT-TEST-EVIDENCE"], "reviewed_at": "2026-12-23T00:00:00Z"})
    candidate["reviews"]["security_review"].update({"applicable": False, "reviewer_id": "unit-security-scope", "reviewer_role": "SECURITY_PRIVACY_REVIEWER", "reviewed_at": "2026-12-23T00:00:00Z", "rationale": "Not assessed as a separate security review in this synthetic test."})
    candidate["assessment_status"] = "COMPLIANT"
    candidate["notes"] = ["SYNTHETIC UNIT TEST ONLY; NOT A REAL SKILL ASSESSMENT."]
    assert sc.derive_decision(candidate)["status"] == "COMPLIANT"
    assert sc.validate_assessment(candidate, CAT, root=tmp_path) == []


def test_tampered_evidence_file_is_rejected(tmp_path: Path):
    _, template = load_work_records()[0]
    candidate = copy.deepcopy(template)
    p = tmp_path / "tampered.txt"
    p.write_text("changed", encoding="utf-8")
    candidate["evidence_register"] = [{
        "evidence_id": "E1", "path": "tampered.txt", "sha256": "0" * 64,
        "evidence_type": "TEST", "control_refs": ["SCL-001"], "verification_status": "VERIFIED",
        "verified_by": "tester", "verified_at": "2026-12-23T00:00:00Z"
    }]
    errors = sc.validate_assessment(candidate, CAT, root=tmp_path)
    assert "VERIFIED_EVIDENCE_HASH_MISMATCH:E1" in errors


def test_evidence_path_traversal_is_rejected(tmp_path: Path):
    _, template = load_work_records()[0]
    candidate = copy.deepcopy(template)
    outside = tmp_path.parent / "outside-evidence.txt"
    outside.write_text("outside", encoding="utf-8")
    candidate["evidence_register"] = [{
        "evidence_id": "E-ESCAPE", "path": "../outside-evidence.txt", "sha256": hashlib.sha256(outside.read_bytes()).hexdigest(),
        "evidence_type": "TEST", "control_refs": ["SCL-001"], "verification_status": "VERIFIED",
        "verified_by": "tester", "verified_at": "2026-12-23T00:00:00Z"
    }]
    errors = sc.validate_assessment(candidate, CAT, root=tmp_path)
    assert "EVIDENCE_PATH_ESCAPES_ROOT:E-ESCAPE" in errors


def test_security_review_if_applicable_requires_independent_pass_and_evidence():
    _, record = load_work_records()[0]
    candidate = copy.deepcopy(record)
    candidate["reviews"]["security_review"].update({"applicable": True, "rationale": None})
    errors = sc.validate_assessment(candidate, CAT)
    assert "APPLICABLE_SECURITY_REVIEW_NOT_PASSED_WITH_INDEPENDENT_EVIDENCE" in errors


def test_all_numbered_standard_clauses_are_mapped_to_controls():
    path = ROOT / "conformance/standard-clause-control-matrix.csv"
    with path.open(encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.DictReader(stream))
    assert len(rows) == 116
    assert all(row["mapping_type"] in {"DIRECT", "INHERITED"} for row in rows)
    assert all(row["control_ids"] for row in rows)


def test_control_catalog_is_bound_to_exact_standard_file_hash():
    assert CAT["standard_id"] == "SKL-STD-001"
    assert CAT["standard_version"] == "1.2.0"
    assert CAT["standard_status"] == "Published — Engineering Reference"
    assert CAT["standard_sha256"] == hashlib.sha256((ROOT / CAT["standard_source"]).read_bytes()).hexdigest()


def test_gate_authority_mapping_is_enforced_for_release_approval():
    _, record = load_work_records()[0]
    candidate = copy.deepcopy(record)
    gate = next(g for g in candidate["gates"] if g["gate_id"] == "G6")
    gate.update({"applicability": "APPLICABLE", "status": "PASS", "evidence_refs": ["MISSING"], "reviewer_id": "not-release", "reviewer_role": "QA_REVIEWER", "reviewed_at": "2026-12-23T00:00:00Z"})
    errors = sc.validate_assessment(candidate, CAT)
    assert any(x.startswith("GATE_REVIEWER_ROLE_NOT_AUTHORIZED:G6") for x in errors)
