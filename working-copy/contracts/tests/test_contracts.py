import json
from copy import deepcopy
from pathlib import Path

from jsonschema import Draft202012Validator


ROOT = Path(__file__).resolve().parents[3]
WORK = ROOT / "working-copy" / "contracts"
BASE = ROOT / "software-construction-ecosystem" / "contracts"


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def validate(schema_path, example_path):
    schema = load(schema_path)
    example = load(example_path)
    Draft202012Validator.check_schema(schema)
    errors = sorted(Draft202012Validator(schema).iter_errors(example), key=lambda e: list(e.path))
    return example, errors


def test_pdr_positive_example():
    pdr_schema = BASE / "json-schema" / "project-discovery-record.schema.json"
    pdr_example = BASE / "examples" / "project-discovery-record.example.json"
    _, errors = validate(pdr_schema, pdr_example)
    assert not errors


def test_pdr_rejects_missing_open_questions():
    pdr_schema = BASE / "json-schema" / "project-discovery-record.schema.json"
    pdr_example = BASE / "examples" / "project-discovery-record.example.json"
    pdr_negative = deepcopy(load(pdr_example))
    pdr_negative.pop("open_questions")
    pdr_errors = list(Draft202012Validator(load(pdr_schema)).iter_errors(pdr_negative))
    assert pdr_errors


def test_scm_positive_example():
    scm_schema = BASE / "json-schema" / "solution-capability-map.schema.json"
    scm_example = BASE / "examples" / "solution-capability-map.example.json"
    _, errors = validate(scm_schema, scm_example)
    assert not errors


def test_scm_rejects_missing_approval_state():
    scm_schema = BASE / "json-schema" / "solution-capability-map.schema.json"
    scm_example = BASE / "examples" / "solution-capability-map.example.json"
    scm_negative = deepcopy(load(scm_example))
    scm_negative.pop("approval_state")
    scm_errors = list(Draft202012Validator(load(scm_schema)).iter_errors(scm_negative))
    assert scm_errors


COMPANION_CONTRACTS = [
    ("SystemArchitectureDecision", "system-architecture-decision"),
    ("ComponentArchitectureDecision", "component-architecture-decision"),
    ("TechnologyDecisionRecord", "technology-decision-record"),
    ("CrossComponentCompatibility", "cross-component-compatibility"),
]


def test_companion_positive_examples():
    for _, stem in COMPANION_CONTRACTS:
        schema_path = WORK / "json-schema" / f"{stem}.schema.json"
        example_path = WORK / "examples" / f"{stem}.example.json"
        _, errors = validate(schema_path, example_path)
        assert not errors, f"{stem} failed validation: {errors}"


def test_companion_rejects_missing_unknowns():
    for _, stem in COMPANION_CONTRACTS:
        schema_path = WORK / "json-schema" / f"{stem}.schema.json"
        example_path = WORK / "examples" / f"{stem}.example.json"
        record = load(example_path)
        record.pop("unknowns")
        validator = Draft202012Validator(load(schema_path))
        record_errors = list(validator.iter_errors(record))
        assert record_errors, f"{stem} did not reject missing unknowns"


def test_skill_coverage_registry_valid():
    registry_schema = load(WORK / "skill-coverage-schema.json")
    registry = load(WORK / "skill-coverage-registry.json")
    Draft202012Validator.check_schema(registry_schema)
    registry_errors = list(Draft202012Validator(registry_schema).iter_errors(registry))
    assert not registry_errors


def test_skill_registry_has_87_entries():
    registry = load(WORK / "skill-coverage-registry.json")
    assert len(registry["skills"]) == 87


def test_missing_skill_state_exists():
    registry = load(WORK / "skill-coverage-registry.json")
    missing = next((s for s in registry["skills"] if s["missing_skill"]), None)
    assert missing is not None


def test_no_qualified_skill_lacks_evidence():
    registry = load(WORK / "skill-coverage-registry.json")
    for skill in registry["skills"]:
        if skill["qualification_status"] == "QUALIFIED":
            assert skill["qualification_evidence_refs"]


def main():
    test_fns = [
        ("PDR positive example", test_pdr_positive_example),
        ("PDR rejects missing open_questions", test_pdr_rejects_missing_open_questions),
        ("SCM positive example", test_scm_positive_example),
        ("SCM rejects missing approval_state", test_scm_rejects_missing_approval_state),
        ("Companion positive examples", test_companion_positive_examples),
        ("Companion rejects missing unknowns", test_companion_rejects_missing_unknowns),
        ("Skill coverage registry 87-skill validation", test_skill_coverage_registry_valid),
        ("Skill registry contains exactly 87 entries", test_skill_registry_has_87_entries),
        ("Missing-skill state exists for unknown entries", test_missing_skill_state_exists),
        ("No QUALIFIED skill lacks evidence", test_no_qualified_skill_lacks_evidence),
    ]
    failed = []
    print("P3 contract validation")
    for name, fn in test_fns:
        try:
            fn()
            print(f"PASS: {name}")
        except AssertionError as exc:
            print(f"FAIL: {name} ({exc})")
            failed.append(name)
    if failed:
        raise SystemExit("failed checks: " + ", ".join(failed))


if __name__ == "__main__":
    main()
