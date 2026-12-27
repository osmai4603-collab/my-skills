#!/usr/bin/env python3
"""Migrate an execution-plan manifest from schema 1.0.0 to 1.1.0 safely."""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

from validate_plan import LEGACY_SCHEMA_VERSION, SCHEMA_VERSION, validate_manifest_schema


def migrate(data: dict) -> dict:
    if data.get("schema_version") != LEGACY_SCHEMA_VERSION:
        raise ValueError(f"input schema_version must be {LEGACY_SCHEMA_VERSION}")
    migrated = dict(data)
    migrated["schema_version"] = SCHEMA_VERSION
    migrated["planning_readiness_gates"] = [
        {
            "gate_id": f"PG{i}",
            "status": "NOT_RUN",
            "checked_at": None,
            "reviewer": None,
            "evidence_refs": [],
            "decision_basis": "Not reassessed during schema migration.",
            "blockers": [],
            "limitations": ["Gate must be assessed against current source and project evidence."],
        }
        for i in range(9)
    ]
    migrated["evidence_registry"] = []
    normalized_risks = []
    used_ids: set[str] = set()
    allowed_categories = {"TECHNICAL", "SECURITY", "DATA", "OPERATIONAL", "REGULATORY", "SCHEDULE", "INTEGRATION", "OTHER"}
    for index, legacy_risk in enumerate(data.get("risks", []), start=1):
        original = legacy_risk if isinstance(legacy_risk, dict) else {"legacy_value": legacy_risk}
        candidate_id = original.get("risk_id")
        if not isinstance(candidate_id, str) or not re.fullmatch(r"RISK-[0-9]{3,}", candidate_id) or candidate_id in used_ids:
            candidate_id = f"RISK-{900000 + index:06d}"
            while candidate_id in used_ids:
                index += 1
                candidate_id = f"RISK-{900000 + index:06d}"
        used_ids.add(candidate_id)
        description = next((original.get(key) for key in ("description", "statement", "title", "summary") if isinstance(original.get(key), str) and original.get(key).strip()), "Legacy risk record requires reassessment")
        raw_category = original.get("category")
        category = raw_category if isinstance(raw_category, str) and raw_category in allowed_categories else "OTHER"
        normalized_risks.append({
            "risk_id": candidate_id,
            "description": description,
            "category": category,
            "assessment_status": "UNASSESSED",
            "factors": {},
            "level": "UNKNOWN",
            "hard_escalation_triggers": None,
            "mitigations": [],
            "owner": original.get("owner") if isinstance(original.get("owner"), str) else None,
            "reviewed_at": None,
            "limitations": ["Migrated from schema 1.0.0; risk factors and hard escalation triggers have not been reassessed."],
            "legacy_source_record": original,
        })
    migrated["risks"] = normalized_risks
    return migrated


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="source manifest using schema 1.0.0")
    parser.add_argument("destination", type=Path, help="new destination manifest; source is never overwritten")
    parser.add_argument("--force", action="store_true", help="allow replacing an existing destination file")
    args = parser.parse_args()

    try:
        data = json.loads(args.source.read_text(encoding="utf-8"))
    except FileNotFoundError:
        print(f"ERROR: source not found: {args.source}", file=sys.stderr)
        return 2
    except json.JSONDecodeError as exc:
        print(f"ERROR: source is not valid JSON: {exc}", file=sys.stderr)
        return 2
    except OSError as exc:
        print(f"ERROR: cannot read source: {exc}", file=sys.stderr)
        return 2

    if not isinstance(data, dict):
        print("ERROR: manifest root must be a JSON object", file=sys.stderr)
        return 2

    bundle_root = Path(__file__).resolve().parents[2]
    source_errors = validate_manifest_schema(data, bundle_root)
    if source_errors:
        for error in source_errors:
            print(f"ERROR: source manifest invalid: {error}")
        return 1

    if args.destination.exists() and not args.force:
        print(f"ERROR: destination already exists; use --force only after preserving it: {args.destination}", file=sys.stderr)
        return 2

    try:
        migrated = migrate(data)
        # Validate the generated structure; readiness remains NOT_RUN by design.
        schema_errors = validate_manifest_schema(migrated, bundle_root)
        if schema_errors:
            for error in schema_errors:
                print(f"ERROR: migrated manifest invalid: {error}")
            return 1
        args.destination.parent.mkdir(parents=True, exist_ok=True)
        temp_path = args.destination.with_name(args.destination.name + ".tmp")
        temp_path.write_text(json.dumps(migrated, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        temp_path.replace(args.destination)
    except (OSError, ValueError) as exc:
        print(f"ERROR: migration failed: {exc}", file=sys.stderr)
        return 1

    print(f"PASS: migrated {args.source} to {args.destination} (schema {SCHEMA_VERSION})")
    print("IMPORTANT: PG0-PG8 were set to NOT_RUN and evidence_registry is empty; baseline qualification is intentionally blocked until reassessed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
