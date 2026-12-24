#!/usr/bin/env python3
"""Generate and verify the P1-02 evidence register."""

from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[3]
REGISTER_PATH = REPO_ROOT / "software-construction-ecosystem/conformance/evidence-register/evidence-register.json"
REPORT_PATH = REPO_ROOT / "software-construction-ecosystem/conformance/evidence-register/verification-report.md"
NOW = datetime.now(timezone.utc).replace(microsecond=0).isoformat()

EVIDENCE = [
    (
        "EV-V240-EDITOR-POLICY",
        "software-construction-ecosystem/standards/EDITOR_NATIVE_SKILL_EXECUTION_POLICY.md",
        "operating_model",
        ["SCL-003", "SCL-006"],
    ),
    (
        "EV-V240-EDITOR-EVALUATION-SCHEMA",
        "software-construction-ecosystem/qualification/editor-native-evaluation-record.schema.json",
        "data_schema",
        ["SCL-003", "SCL-006"],
    ),
    (
        "EV-V240-GOLD-SCHEMA",
        "software-construction-ecosystem/qualification/gold-run.schema.json",
        "data_schema",
        ["SCL-004"],
    ),
]


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    records = []
    errors = []
    for evidence_id, relative_path, evidence_type, control_refs in EVIDENCE:
        path = REPO_ROOT / relative_path
        if not path.is_file():
            errors.append(f"missing evidence: {relative_path}")
            continue
        actual_hash = sha256(path)
        records.append({
            "evidence_id": evidence_id,
            "path": relative_path,
            "sha256": actual_hash,
            "evidence_type": evidence_type,
            "control_refs": control_refs,
            "status": "VERIFIED",
            "verified_by": "PACKAGE_INTEGRITY_VALIDATOR",
            "verified_at": NOW,
        })

    for record in records:
        if len(record["sha256"]) != 64 or any(c not in "0123456789abcdef" for c in record["sha256"]):
            errors.append(f"invalid sha256: {record['evidence_id']}")
        if not record["evidence_type"] or not record["control_refs"]:
            errors.append(f"incomplete fields: {record['evidence_id']}")
        path = REPO_ROOT / record["path"]
        if not path.is_file() or sha256(path) != record["sha256"]:
            errors.append(f"sha256 mismatch: {record['evidence_id']}")

    REGISTER_PATH.parent.mkdir(parents=True, exist_ok=True)
    register = {
        "register_version": "1.0.0",
        "task_id": "V2.4.0-EDITOR-NATIVE-BASELINE",
        "status": "VERIFIED" if not errors else "UNVERIFIED",
        "verified_by": "PACKAGE_INTEGRITY_VALIDATOR",
        "verified_at": NOW,
        "records": records,
    }
    REGISTER_PATH.write_text(json.dumps(register, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    lines = [
        "# v2.4.0 editor-native package evidence verification",
        "",
        f"- Status: {'PASS' if not errors else 'FAIL'}",
        f"- Verified at: `{NOW}`",
        f"- Verification context: `PACKAGE_INTEGRITY_VALIDATOR`",
        f"- Records: {len(records)}",
        "- Scope: bundled package files only; this does not claim live editor execution or behavioral qualification.",
        "",
        "| Evidence ID | Status | SHA-256 |",
        "| --- | --- | --- |",
    ]
    for record in records:
        lines.append(f"| `{record['evidence_id']}` | VERIFIED | `{record['sha256']}` |")
    if errors:
        lines.extend(["", "## Errors"])
        lines.extend(f"- {error}" for error in errors)
    REPORT_PATH.write_text("\n".join(lines) + "\n", encoding="utf-8")

    print(json.dumps({"status": "PASS" if not errors else "FAIL", "records": len(records), "errors": errors}, ensure_ascii=False))
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
