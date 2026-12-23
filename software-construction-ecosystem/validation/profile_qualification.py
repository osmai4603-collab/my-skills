#!/usr/bin/env python3
"""Static inventory and fail-closed resolver qualification for all local Profiles."""
from __future__ import annotations

import argparse
import csv
import itertools
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

try:
    import jsonschema
except ImportError:  # pragma: no cover - explicit diagnostic below
    jsonschema = None

from profile_resolution import resolve_profiles

ROOT = Path(__file__).resolve().parents[1]
PROFILE_SCHEMA = ROOT / "contracts/context-profile.schema.json"
REGISTRY_PATH = ROOT / "contracts/context-profile-registry.json"
REPORT_PATH = ROOT / "qualification/profile-qualification-report.json"
QUEUE_PATH = ROOT / "qualification/profile-owner-review-queue.csv"
CANONICAL_FIELDS = ("profile_id", "profile_version", "dimension", "status", "compatible_with", "incompatible_with", "mandatory_constraints", "validation_status")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=REPORT_PATH)
    parser.add_argument("--queue-output", type=Path, default=QUEUE_PATH)
    args = parser.parse_args()
    if jsonschema is None:
        print("jsonschema is required; install validation/requirements-dev.txt", file=sys.stderr)
        return 2
    schema = json.loads(PROFILE_SCHEMA.read_text(encoding="utf-8"))
    registry = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))
    validator = jsonschema.Draft202012Validator(schema)

    local_files = sorted((ROOT / "skills").glob("*/profiles/*.profile.json"))
    local_records: list[tuple[Path, dict[str, Any]]] = []
    errors: list[str] = []
    for path in local_files:
        try:
            record = json.loads(path.read_text(encoding="utf-8"))
            issues = sorted(validator.iter_errors(record), key=lambda e: list(e.path))
            if issues:
                errors.extend(f"{path.relative_to(ROOT)}: {'/'.join(map(str, issue.path))}: {issue.message}" for issue in issues)
            local_records.append((path, record))
        except Exception as exc:
            errors.append(f"{path.relative_to(ROOT)}: invalid JSON: {exc}")

    registry_records = registry.get("profiles", [])
    by_identity: dict[tuple[str, str], list[tuple[Path, dict[str, Any]]]] = defaultdict(list)
    for path, record in local_records:
        by_identity[(record.get("profile_id", ""), record.get("profile_version", ""))].append((path, record))

    registry_by_identity: dict[tuple[str, str], dict[str, Any]] = {}
    for item in registry_records:
        key = (item.get("profile_id", ""), item.get("profile_version", ""))
        if key in registry_by_identity:
            errors.append(f"duplicate registry identity: {key[0]}@{key[1]}")
        registry_by_identity[key] = item

    for identity, local_items in sorted(by_identity.items()):
        canonical = registry_by_identity.get(identity)
        if canonical is None:
            errors.append(f"local Profile missing from registry: {identity[0]}@{identity[1]}")
            continue
        expected_paths = set(canonical.get("source_paths", []))
        actual_paths = {path.relative_to(ROOT).as_posix() for path, _ in local_items}
        if expected_paths != actual_paths:
            errors.append(f"source-path ownership mismatch for {identity[0]}@{identity[1]}")
        owners = set(canonical.get("owner_skill_ids", []))
        for path, record in local_items:
            skill_slug = path.parts[-3]
            expected_owner = f"software-construction.{skill_slug}"
            if record.get("owner_skill_id") != expected_owner:
                errors.append(f"{path.relative_to(ROOT)}: owner_skill_id mismatch")
            if expected_owner not in owners:
                errors.append(f"{identity[0]}@{identity[1]}: owner not aggregated in shared registry")
            for field in CANONICAL_FIELDS:
                if record.get(field) != canonical.get(field):
                    errors.append(f"{identity[0]}@{identity[1]}: local/registry field mismatch: {field}")

    orphan_registry = set(registry_by_identity) - set(by_identity)
    for profile_id, version in sorted(orphan_registry):
        errors.append(f"registry Profile has no local source declaration: {profile_id}@{version}")

    # Verify every singleton remains non-operational until explicitly active and supported.
    singleton_statuses = Counter()
    for profile_id, version in sorted(registry_by_identity):
        result = resolve_profiles(registry, [{"profile_id": profile_id, "profile_version": version}])
        singleton_statuses[result["resolution_status"]] += 1
        if result["resolution_status"] == "resolved":
            errors.append(f"unapproved Profile resolved operationally: {profile_id}@{version}")

    # Exhaustively test every unordered pair to ensure no unassessed selection resolves.
    pairs_tested = 0
    pair_statuses = Counter()
    pair_errors = 0
    profile_items = sorted(registry_records, key=lambda p: (p.get("profile_id", ""), p.get("profile_version", "")))
    for left, right in itertools.combinations(profile_items, 2):
        pairs_tested += 1
        result = resolve_profiles(registry, [
            {"profile_id": left["profile_id"], "profile_version": left["profile_version"]},
            {"profile_id": right["profile_id"], "profile_version": right["profile_version"]},
        ])
        pair_statuses[result["resolution_status"]] += 1
        if result["resolution_status"] == "resolved":
            pair_errors += 1
            errors.append(f"unassessed Profile pair resolved: {left['profile_id']} + {right['profile_id']}")

    # Produce a deterministic owner review queue. This surfaces profile definition
    # completeness; it deliberately does not auto-fill domain-specific constraints.
    queue_rows = []
    for path, record in local_records:
        auto_normalized = "auto-normalized" in record.get("description", "").lower()
        empty_constraints = not bool(record.get("mandatory_constraints"))
        empty_effects = not bool(record.get("composition_effects"))
        no_compatibility = not record.get("compatible_with") and not record.get("incompatible_with")
        if auto_normalized and empty_constraints:
            priority = "P0"
        elif empty_constraints or empty_effects:
            priority = "P1"
        elif no_compatibility:
            priority = "P2"
        else:
            priority = "P3"
        flags = []
        if auto_normalized: flags.append("AUTO_NORMALIZED_DESCRIPTION")
        if empty_constraints: flags.append("NO_MANDATORY_CONSTRAINTS")
        if empty_effects: flags.append("NO_COMPOSITION_EFFECTS")
        if no_compatibility: flags.append("NO_COMPATIBILITY_DECLARATIONS")
        queue_rows.append({
            "profile_id": record.get("profile_id", ""),
            "profile_version": record.get("profile_version", ""),
            "owner_skill_id": record.get("owner_skill_id", ""),
            "dimension": record.get("dimension", ""),
            "source_path": path.relative_to(ROOT).as_posix(),
            "priority": priority,
            "review_flags": ";".join(flags),
            "status": "OWNER_REVIEW_REQUIRED_NOT_ASSESSED",
        })

    # Every Profile should stay a draft/not_assessed record in this baseline.
    lifecycle_counts = Counter((p.get("status"), p.get("validation_status")) for p in registry_records)
    if any(status != "draft" or validation != "not_assessed" for status, validation in lifecycle_counts):
        errors.append("registry contains a Profile whose lifecycle differs from draft/not_assessed baseline")

    review_flag_counts = Counter(flag for row in queue_rows for flag in row["review_flags"].split(";") if flag)
    report = {
        "qualification_version": "1.0.0",
        "result": "STATIC_QUALIFICATION_PASS" if not errors else "STATIC_QUALIFICATION_FAIL",
        "local_profile_files": len(local_records),
        "unique_local_identities": len(by_identity),
        "registry_records": len(registry_records),
        "schema_validation_errors": sum(1 for e in errors if ": " in e),
        "singleton_resolutions": sum(singleton_statuses.values()),
        "singleton_resolution_statuses": dict(singleton_statuses),
        "pairwise_compositions_tested": pairs_tested,
        "pairwise_resolution_statuses": dict(pair_statuses),
        "unexpected_operational_resolutions": pair_errors,
        "lifecycle_counts": {f"{status}/{validation}": count for (status, validation), count in lifecycle_counts.items()},
        "owner_review_flag_counts": dict(review_flag_counts),
        "owner_review_queue_rows": len(queue_rows),
        "owner_review_priority_counts": dict(Counter(row["priority"] for row in queue_rows)),
        "errors": errors,
        "operational_support": "NOT_ASSESSED for every Profile",
        "interpretation": "This proves schema/inventory/ownership consistency and fail-closed gating over singleton and all pair selections. It does not prove semantic correctness, performance or operational support of a Profile.",
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    args.queue_output.parent.mkdir(parents=True, exist_ok=True)
    with args.queue_output.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=["profile_id", "profile_version", "owner_skill_id", "dimension", "source_path", "priority", "review_flags", "status"])
        writer.writeheader()
        writer.writerows(sorted(queue_rows, key=lambda row: (row["priority"], row["owner_skill_id"], row["profile_id"])))
    print(json.dumps({k: v for k, v in report.items() if k not in {"errors"}}, ensure_ascii=False, indent=2))
    if errors:
        print("\nERRORS:\n" + "\n".join(errors[:100]), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
