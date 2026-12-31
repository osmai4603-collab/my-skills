#!/usr/bin/env python3
"""Create immutable contract revisions and refresh dependent contracts safely.

A WorkPackage revision automatically creates new DRAFT revisions of its active
Execution and Verification Contracts because both pin the WorkPackage revision.
No approval is carried forward. The manifest is switched only after all files
have been staged and preflighted.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import os
import shutil
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

try:
    from jsonschema import Draft202012Validator, FormatChecker
except ImportError:
    print("ERROR: install jsonschema>=4.18,<5", file=sys.stderr)
    raise SystemExit(2)

ROOT = Path(__file__).resolve().parents[1]
SCHEMA_NAMES = {
    "WORK_PACKAGE": "work-package.schema.json",
    "EXECUTION": "execution-contract.schema.json",
    "VERIFICATION": "verification-contract.schema.json",
}
GROUPS = {
    "WORK_PACKAGE": "work_packages",
    "EXECUTION": "execution_contracts",
    "VERIFICATION": "verification_contracts",
}
ID_FIELDS = {
    "WORK_PACKAGE": "work_package_id",
    "EXECUTION": "execution_contract_id",
    "VERIFICATION": "verification_contract_id",
}


def validate_document(kind: str, document: dict) -> list[str]:
    schema_path = ROOT / "contracts" / "schemas" / SCHEMA_NAMES[kind]
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    return [f"{list(e.absolute_path)} {e.message}" for e in Draft202012Validator(schema, format_checker=FormatChecker()).iter_errors(document)]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("manifest", type=Path)
    ap.add_argument("--type", required=True, choices=list(GROUPS))
    ap.add_argument("--id", required=True)
    ap.add_argument("--replacement", required=True, type=Path)
    ap.add_argument("--change-id", required=True)
    ap.add_argument("--requested-by", default="Contract revision utility")
    args = ap.parse_args()

    manifest = args.manifest.resolve()
    root = manifest.parent
    backup = manifest.with_suffix(manifest.suffix + ".bak")
    if backup.exists():
        print(f"ERROR: refusing to overwrite backup {backup}")
        return 2

    try:
        plan = json.loads(manifest.read_text(encoding="utf-8"))
        replacement = json.loads(args.replacement.read_text(encoding="utf-8"))
    except Exception as exc:
        print(f"ERROR: cannot read manifest/replacement: {exc}")
        return 2

    active_group = GROUPS[args.type]
    id_field = ID_FIELDS[args.type]
    active_entries = [e for e in plan.get(active_group, []) if e.get(id_field) == args.id]
    if len(active_entries) != 1:
        print(f"ERROR: expected exactly one active {args.type} {args.id}; found {len(active_entries)}")
        return 2

    changes: list[dict] = []

    def load_active(kind: str, entry: dict) -> tuple[Path, dict]:
        path = (root / entry["contract_ref"]["path"]).resolve()
        if root not in path.parents or not path.is_file():
            raise ValueError(f"unsafe or missing active contract path: {entry['contract_ref']['path']}")
        return path, json.loads(path.read_text(encoding="utf-8"))

    try:
        target_entry = active_entries[0]
        target_path, target_old = load_active(args.type, target_entry)
        old_revision = target_old["contract_revision"]
        if replacement.get(id_field) != args.id or replacement.get("contract_type") != args.type:
            raise ValueError("replacement must preserve contract_type and contract ID")
        if not isinstance(replacement.get("contract_revision"), int) or replacement["contract_revision"] <= old_revision:
            raise ValueError("replacement contract_revision must be greater than the active revision")
        now = datetime.now(timezone.utc).isoformat()
        replacement = dict(replacement)
        replacement["updated_at"] = now
        replacement["contract_status"] = "DRAFT"
        errors = validate_document(args.type, replacement)
        if errors:
            raise ValueError("replacement fails schema after DRAFT reset: " + "; ".join(errors))

        affected_entries = [(args.type, target_entry, target_path, target_old, replacement)]
        if args.type == "WORK_PACKAGE":
            new_wp_ref = {
                "contract_type": "WORK_PACKAGE",
                "id": replacement["work_package_id"],
                "contract_revision": replacement["contract_revision"],
                "schema_version": replacement["schema_version"],
            }
            for kind in ("EXECUTION", "VERIFICATION"):
                for entry in plan.get(GROUPS[kind], []):
                    if entry.get("work_package_id") != args.id:
                        continue
                    old_path, old_doc = load_active(kind, entry)
                    revised = dict(old_doc)
                    revised["contract_revision"] = old_doc["contract_revision"] + 1
                    revised["updated_at"] = now
                    revised["contract_status"] = "DRAFT"
                    revised["work_package_ref"] = new_wp_ref
                    errors = validate_document(kind, revised)
                    if errors:
                        raise ValueError(f"dependent {kind} {entry.get(ID_FIELDS[kind])} cannot be revised: " + "; ".join(errors))
                    affected_entries.append((kind, entry, old_path, old_doc, revised))

        # For execution/verification revisions, the replacement must pin the exact active WP.
        if args.type != "WORK_PACKAGE":
            wp_entry = next((w for w in plan.get("work_packages", []) if w.get("work_package_id") == target_entry.get("work_package_id")), None)
            if not wp_entry:
                raise ValueError("the target contract has no active WorkPackage")
            wr = wp_entry["contract_ref"]
            expected = {"contract_type": "WORK_PACKAGE", "id": wp_entry["work_package_id"], "contract_revision": wr["revision"], "schema_version": wr["schema_version"]}
            if replacement.get("work_package_ref") != expected:
                raise ValueError("replacement must pin the exact active WorkPackage revision/schema")
            replacement = dict(replacement)
            replacement["updated_at"] = now
            replacement["contract_status"] = "DRAFT"
            affected_entries[0] = (args.type, target_entry, target_path, target_old, replacement)
            errors = validate_document(args.type, replacement)
            if errors:
                raise ValueError("replacement fails schema after DRAFT reset: " + "; ".join(errors))

        archive_dir = root / "contracts" / "history"
        planned_writes: list[tuple[Path, bytes]] = []
        planned_updates: list[dict] = []
        new_contract_refs: list[str] = []
        for kind, entry, old_path, old_doc, new_doc in affected_entries:
            contract_id = old_doc[ID_FIELDS[kind]]
            oldrev = old_doc["contract_revision"]
            newrev = new_doc["contract_revision"]
            archive = archive_dir / f"{contract_id}-r{oldrev}.json"
            new_path = old_path.parent / f"{contract_id}-r{newrev}.json"
            if archive.exists() or new_path.exists():
                raise ValueError(f"revision/archive collision for {contract_id}: {archive if archive.exists() else new_path}")
            old_bytes = old_path.read_bytes()
            digest = hashlib.sha256(old_bytes).hexdigest()
            planned_writes.append((archive, old_bytes))
            planned_writes.append((new_path, (json.dumps(new_doc, ensure_ascii=False, indent=2) + "\n").encode()))
            rel_archive = archive.relative_to(root).as_posix()
            plan.setdefault("contract_history", []).append({
                "contract_type": kind, "contract_id": contract_id, "contract_revision": oldrev,
                "schema_version": old_doc["schema_version"], "path": rel_archive,
                "record_status": "SUPERSEDED", "archived_at": now,
                "superseded_by_revision": newrev, "change_id": args.change_id,
                "content_sha256": digest,
            })
            entry["contract_ref"] = {
                "id": contract_id, "revision": newrev, "schema_version": new_doc["schema_version"],
                "path": new_path.relative_to(root).as_posix(),
            }
            planned_updates.append({"contract_type": kind, "id": contract_id, "from_revision": oldrev, "to_revision": newrev})
            new_contract_refs.append(f"{kind}:{contract_id}@{newrev}")

        plan["updated_at"] = now
        plan["status"] = "REPLANNING"
        change_type = {"WORK_PACKAGE": "WORK_PACKAGE", "EXECUTION": "EXECUTION_METHOD", "VERIFICATION": "VERIFICATION_METHOD"}[args.type]
        plan.setdefault("change_log", []).append({
            "change_id": args.change_id, "change_type": change_type,
            "summary": f"Revise {args.type} {args.id}; dependent contract revisions were refreshed where required.",
            "requested_by": args.requested_by, "requested_at": now, "status": "ANALYZED",
            "target_ids": [args.id],
            "affected_contract_refs": [{"contract_type": x["contract_type"], "id": x["id"], "revision": x["from_revision"]} for x in planned_updates],
            "resulting_revision_refs": new_contract_refs,
        })
        manifest_bytes = (json.dumps(plan, ensure_ascii=False, indent=2) + "\n").encode()

        # Stage all data on the same filesystem; manifest switch is the final operation.
        with tempfile.TemporaryDirectory(prefix="tca-revision-") as td:
            stage = Path(td)
            staged = []
            for index, (dest, data) in enumerate(planned_writes):
                tmp = stage / f"write-{index}.tmp"
                tmp.write_bytes(data)
                staged.append((tmp, dest))
            staged_manifest = stage / "manifest.json"
            staged_manifest.write_bytes(manifest_bytes)
            staged_backup = stage / "manifest.bak"
            shutil.copy2(manifest, staged_backup)
            created: list[Path] = []
            try:
                archive_dir.mkdir(parents=True, exist_ok=True)
                for tmp, dest in staged:
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    os.replace(tmp, dest)
                    created.append(dest)
                shutil.copy2(staged_backup, backup)
                os.replace(staged_manifest, manifest)
            except Exception:
                for path in reversed(created):
                    path.unlink(missing_ok=True)
                backup.unlink(missing_ok=True)
                raise

        print(json.dumps({"status": "REPLANNING", "revisions": planned_updates, "manifest_backup": str(backup), "all_affected_contracts_reset_to_draft": True, "approval_reset": True}, ensure_ascii=False, indent=2))
        return 0
    except Exception as exc:
        print(f"ERROR: revision operation failed closed: {exc}")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
