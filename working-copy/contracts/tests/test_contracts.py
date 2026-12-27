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


def main():
    checks = []

    pdr_schema = BASE / "json-schema" / "project-discovery-record.schema.json"
    pdr_example = BASE / "examples" / "project-discovery-record.example.json"
    _, errors = validate(pdr_schema, pdr_example)
    checks.append(("PDR positive example", not errors))

    pdr = load(pdr_example)
    pdr_negative = deepcopy(pdr)
    pdr_negative.pop("open_questions")
    Draft202012Validator(load(pdr_schema))
    pdr_errors = list(Draft202012Validator(load(pdr_schema)).iter_errors(pdr_negative))
    checks.append(("PDR rejects missing open_questions", bool(pdr_errors)))

    scm_schema = BASE / "json-schema" / "solution-capability-map.schema.json"
    scm_example = BASE / "examples" / "solution-capability-map.example.json"
    _, errors = validate(scm_schema, scm_example)
    checks.append(("SCM positive example", not errors))

    scm = load(scm_example)
    scm_negative = deepcopy(scm)
    scm_negative.pop("approval_state")
    scm_errors = list(Draft202012Validator(load(scm_schema)).iter_errors(scm_negative))
    checks.append(("SCM rejects missing approval_state", bool(scm_errors)))

    companion = [
        ("SystemArchitectureDecision", "system-architecture-decision"),
        ("ComponentArchitectureDecision", "component-architecture-decision"),
        ("TechnologyDecisionRecord", "technology-decision-record"),
        ("CrossComponentCompatibility", "cross-component-compatibility"),
    ]
    for contract_name, stem in companion:
        schema_path = WORK / "json-schema" / f"{stem}.schema.json"
        example_path = WORK / "examples" / f"{stem}.example.json"
        _, errors = validate(schema_path, example_path)
        checks.append((f"{contract_name} positive example", not errors))

        record = load(example_path)
        record.pop("unknowns")
        validator = Draft202012Validator(load(schema_path))
        record_errors = list(validator.iter_errors(record))
        checks.append((f"{contract_name} rejects missing unknowns", bool(record_errors)))

    registry_schema = load(WORK / "skill-coverage-schema.json")
    registry = load(WORK / "skill-coverage-registry.json")
    Draft202012Validator.check_schema(registry_schema)
    registry_errors = list(Draft202012Validator(registry_schema).iter_errors(registry))
    checks.append(("Skill coverage registry 87-skill validation", not registry_errors))
    checks.append(("Skill registry contains exactly 87 entries", len(registry["skills"]) == 87))

    missing = next((s for s in registry["skills"] if s["missing_skill"]), None)
    checks.append(("Missing-skill state exists for unknown entries", missing is not None))

    qualified = [s for s in registry["skills"] if s["qualification_status"] == "QUALIFIED"]
    for skill in qualified:
        if not skill["qualification_evidence_refs"]:
            qualified = []
            break
    checks.append(("No QUALIFIED skill lacks evidence", len(qualified) == len([s for s in registry["skills"] if s["qualification_status"] == "QUALIFIED"])))

    failed = [name for name, passed in checks if not passed]
    print("P3 contract validation")
    for name, passed in checks:
        print(f"{'PASS' if passed else 'FAIL'}: {name}")
    if failed:
        raise SystemExit("failed checks: " + ", ".join(failed))


if __name__ == "__main__":
    main()
