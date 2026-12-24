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
    ("EV-P1-01-ARD", "docs/archive/plans/solo-engineer-ai-role-qualification/evidence/ARD-P1-01.md", "task_completion", ["SCL-001", "SCL-002"]),
    ("EV-P1-02-ARD", "docs/archive/plans/solo-engineer-ai-role-qualification/evidence/ARD-P1-02.md", "task_completion", ["SCL-001", "SCL-002"]),
    ("EV-P2-01-PROGRESS", "docs/archive/plans/solo-engineer-ai-role-qualification/evidence/ARD-P2-01.md", "progress_record", ["SCL-007", "SCL-008"]),
    ("EV-P3-02-ARD", "docs/archive/plans/solo-engineer-ai-role-qualification/evidence/ARD-P3-02.md", "task_completion", ["SCL-003", "SCL-007"]),
    ("EV-P1-01-OPERATING-MODEL", "docs/archive/plans/solo-engineer-ai-role-qualification/operating-model.md", "governance", ["SCL-001", "SCL-002"]),
    ("EV-P1-01-EXECUTION-PLAN", "docs/archive/plans/solo-engineer-ai-role-qualification/execution-plan.json", "plan_baseline", ["SCL-001", "SCL-002"]),
    ("EV-P3-01-DESIGN", "software-construction-ecosystem/qualification/adapter-design/adapter-design.md", "security_design", ["SCL-003", "SCL-006"]),
    ("EV-P3-01-ARD", "docs/archive/plans/solo-engineer-ai-role-qualification/evidence/ARD-P3-01.md", "task_completion", ["SCL-003", "SCL-006"]),
    ("EV-P3-01-CONTRACT", "software-construction-ecosystem/contracts/legacy/adapter-contract.json", "api_contract", ["SCL-003", "SCL-006"]),
    ("EV-P3-GOLD-SCHEMA", "software-construction-ecosystem/qualification/gold-run.schema.json", "data_schema", ["SCL-004"]),
    ("EV-P3-RACE-LOG", "docs/archive/plans/m4-m5-conformance-and-runtime-qualification/evidence/go-test-race.log", "test_evidence", ["SCL-007"]),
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
            "verified_by": "SOLO_ENGINEER_AI_ROLE_SEPARATED",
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
        "task_id": "P1-02",
        "status": "VERIFIED" if not errors else "UNVERIFIED",
        "verified_by": "SOLO_ENGINEER_AI_ROLE_SEPARATED",
        "verified_at": NOW,
        "records": records,
    }
    REGISTER_PATH.write_text(json.dumps(register, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    lines = [
        "# P1-02 evidence register verification",
        "",
        f"- Status: {'PASS' if not errors else 'FAIL'}",
        f"- Verified at: `{NOW}`",
        f"- Verification context: `SOLO_ENGINEER_AI_ROLE_SEPARATED`",
        f"- Records: {len(records)}",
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
