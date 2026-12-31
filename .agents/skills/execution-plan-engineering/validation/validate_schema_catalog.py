#!/usr/bin/env python3
"""Validate every bundled Draft 2020-12 schema and representative contract examples."""
import json
import sys
from pathlib import Path
from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
PACKAGE_ROOT = ROOT.parent
SCHEMA_DIR = ROOT / "contracts" / "schemas"
EXAMPLE_DIR = ROOT / "contracts" / "examples"
QUALIFICATION_SCHEMA_DIR = ROOT.parent / "qualification" / "security"
RUBRIC_SCHEMA = ROOT.parent / "qualification" / "v4.6.0" / "behavioral-acceptance-rubric.schema.json"
RUBRIC_FILE = ROOT.parent / "qualification" / "v4.6.0" / "behavioral-acceptance-rubric-v4.6.0.json"
VERIFICATION_INDEX_SCHEMA = ROOT.parent / "qualification" / "v4.6.0" / "verification-evidence-index.schema.json"
TRUST_STORE_EXAMPLE = QUALIFICATION_SCHEMA_DIR / "trust-store.example.json"
SAFETY_SCHEMA_DIR = PACKAGE_ROOT / "execution-safety" / "contracts" / "schemas"
SAFETY_INTAKE_SCHEMA = PACKAGE_ROOT / "execution-safety" / "contracts" / "tca-execution-intake.schema.json"
PAIRS = {
    "work-package.example.json": "work-package.schema.json",
    "execution-contract.example.json": "execution-contract.schema.json",
    "verification-contract.example.json": "verification-contract.schema.json",
    "architecture-decision-record.example.json": "architecture-decision-record.schema.json",
}
errors = []
plan_schemas = sorted(SCHEMA_DIR.glob("*.json"))
safety_schemas = sorted(SAFETY_SCHEMA_DIR.glob("*.json")) + [SAFETY_INTAKE_SCHEMA]
security_schemas = sorted(QUALIFICATION_SCHEMA_DIR.glob("*.schema.json"))
for path in plan_schemas + safety_schemas + security_schemas + [RUBRIC_SCHEMA, VERIFICATION_INDEX_SCHEMA]:
    schema = json.loads(path.read_text(encoding="utf-8"))
    try:
        Draft202012Validator.check_schema(schema)
    except Exception as exc:
        errors.append(f"{path}: {exc}")
for example_name, schema_name in PAIRS.items():
    schema = json.loads((SCHEMA_DIR / schema_name).read_text(encoding="utf-8"))
    example = json.loads((EXAMPLE_DIR / example_name).read_text(encoding="utf-8"))
    for err in Draft202012Validator(schema, format_checker=FormatChecker()).iter_errors(example):
        errors.append(f"{example_name}: {list(err.absolute_path)}: {err.message}")
rubric_schema = json.loads(RUBRIC_SCHEMA.read_text(encoding="utf-8"))
rubric = json.loads(RUBRIC_FILE.read_text(encoding="utf-8"))
for err in Draft202012Validator(rubric_schema, format_checker=FormatChecker()).iter_errors(rubric):
    errors.append(f"behavioral rubric {list(err.absolute_path)}: {err.message}")
trust_schema = json.loads((QUALIFICATION_SCHEMA_DIR / "trust-store.schema.json").read_text(encoding="utf-8"))
trust_example = json.loads(TRUST_STORE_EXAMPLE.read_text(encoding="utf-8"))
for err in Draft202012Validator(trust_schema, format_checker=FormatChecker()).iter_errors(trust_example):
    errors.append(f"trust store example {list(err.absolute_path)}: {err.message}")
try:
    from attestation_security import load_trust_store
    loaded_trust = load_trust_store(TRUST_STORE_EXAMPLE)
    if not loaded_trust:
        errors.append("trust store example must contain a parseable Ed25519 public key")
    if any(k.startswith("EXAMPLE") for k in loaded_trust):
        print("NOTE: example trust key is intentionally non-production and must be replaced.")
except Exception as exc:
    errors.append(f"trust store example cannot be loaded: {exc}")
scenario_ids = [x.get("scenario_id") for x in rubric.get("scenarios", [])]
if len(scenario_ids) != len(set(scenario_ids)) or len(scenario_ids) != 44:
    errors.append("behavioral rubric must contain exactly 44 unique scenarios")
if errors:
    print(f"FAIL: {len(errors)} schema/catalog issue(s)")
    for error in errors:
        print("ERROR:", error)
    sys.exit(1)
print(f"PASS: {len(plan_schemas)} planning schemas + {len(safety_schemas)} execution-safety schemas + {len(security_schemas)} security schemas; rubric and Verification Evidence Index schemas; 44-scenario v4.6 rubric and {len(PAIRS)} examples valid.")
