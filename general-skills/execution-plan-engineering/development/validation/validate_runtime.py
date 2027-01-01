#!/usr/bin/env python3
"""Independent post-build Runtime Artifact validator (SCE-SKL-SEP-001 v1.0.0)."""

from __future__ import annotations

import argparse
import fnmatch
import hashlib
import json
import re
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path
from typing import Any

import jsonschema
import yaml

SECRET_PATTERNS = [
    ("SEC-PRIVKEY", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----")),
    ("SEC-AWSKEY", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("SEC-GHTOKEN", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{36,}\b")),
]

TEXT_SUFFIXES = {".md", ".json", ".yaml", ".yml", ".py", ".txt", ".csv"}


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def match_pattern(rel_posix: str, pattern: str) -> bool:
    if pattern.endswith("/**"):
        prefix = pattern[:-3]
        return rel_posix == prefix or rel_posix.startswith(prefix + "/")
    return fnmatch.fnmatchcase(rel_posix, pattern)


def validate_runtime(skill_root: Path, runtime_dir: Path | None = None) -> dict[str, Any]:
    skill_root = skill_root.resolve()
    dist_runtime = (runtime_dir if runtime_dir else (skill_root / "dist" / "runtime")).resolve()

    allowlist = yaml.safe_load((skill_root / "packaging" / "runtime-allowlist.yaml").read_text(encoding="utf-8"))
    schema = json.loads((skill_root / "packaging" / "package-contract.schema.json").read_text(encoding="utf-8"))

    archive_name = allowlist["artifact_name"]
    archive_path = dist_runtime / archive_name
    manifest_path = dist_runtime / "runtime-manifest.json"
    checksums_path = dist_runtime / "MANIFEST.sha256"

    errors: list[str] = []
    redacted_findings: list[dict[str, Any]] = []

    for req in (archive_path, manifest_path, checksums_path):
        if not req.is_file():
            errors.append(f"Missing runtime release artifact: {req.name}")
    if errors:
        return {"status": "FAIL", "errors": errors, "redacted_findings": redacted_findings}

    # 1. Validate external manifest schema & checksums
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    jsonschema.validate(instance=manifest, schema=schema)

    actual_zip_sha = sha256_file(archive_path)
    if manifest["artifact_sha256"] != actual_zip_sha:
        errors.append("External runtime-manifest.json artifact_sha256 does not match archive.")

    checksum_lines = [ln.strip() for ln in checksums_path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    parsed_checksums = {}
    for line in checksum_lines:
        parts = line.split()
        if len(parts) == 2:
            parsed_checksums[parts[1]] = parts[0]
    if "MANIFEST.sha256" in parsed_checksums:
        errors.append("MANIFEST.sha256 MUST NOT self-hash.")
    if parsed_checksums.get(archive_name) != actual_zip_sha:
        errors.append(f"MANIFEST.sha256 mismatch for {archive_name}.")
    if parsed_checksums.get("runtime-manifest.json") != sha256_file(manifest_path):
        errors.append("MANIFEST.sha256 mismatch for runtime-manifest.json.")

    # 2. Inspect archive contents
    required_files = set(allowlist["required_files"])
    forbidden_patterns = list(allowlist.get("forbidden_path_patterns", []))
    manifest_file_map = {item["path"]: item for item in manifest["files"]}

    with zipfile.ZipFile(archive_path, "r") as zf:
        bad = zf.testzip()
        if bad is not None:
            errors.append(f"Corrupt archive entry: {bad}")
        names = zf.namelist()
        name_set = set(names)

        # Completeness
        for req_rel in sorted(required_files):
            if req_rel not in name_set:
                errors.append(f"Missing required file in runtime archive: {req_rel}")
        if "runtime-manifest.json" not in name_set:
            errors.append("Missing runtime-manifest.json inside runtime archive.")

        # Exclusions & content scan (redacted reporting)
        for arcname in sorted(names):
            if ".." in Path(arcname).parts or arcname.startswith("/"):
                errors.append(f"Unsafe path in archive: {arcname}")
            for pat in forbidden_patterns:
                if match_pattern(arcname, pat):
                    errors.append(f"Forbidden path inside archive: {arcname} (pattern: {pat})")

            data = zf.read(arcname)
            if arcname == "runtime-manifest.json":
                inner_manifest = json.loads(data.decode("utf-8"))
                jsonschema.validate(instance=inner_manifest, schema=schema)
                continue

            if arcname not in manifest_file_map:
                errors.append(f"Unlisted file inside archive: {arcname}")
            elif manifest_file_map[arcname]["sha256"] != sha256_bytes(data):
                errors.append(f"SHA-256 mismatch inside archive for: {arcname}")

            # Redacted secret scan (never log matched value)
            if Path(arcname).suffix.lower() in TEXT_SUFFIXES:
                text = data.decode("utf-8", errors="ignore")
                for lineno, line in enumerate(text.splitlines(), start=1):
                    for rule_id, pattern in SECRET_PATTERNS:
                        if pattern.search(line):
                            redacted_findings.append(
                                {
                                    "file": arcname,
                                    "line": lineno,
                                    "rule_id": rule_id,
                                    "category": "SECRET_PATTERN_MATCH",
                                }
                            )
                            errors.append(f"Redacted leakage finding: {rule_id} at {arcname}:{lineno}")

    # 3. Clean-environment smoke test (extract without development tree)
    smoke_status = "PASS"
    smoke_details: list[str] = []
    with tempfile.TemporaryDirectory(prefix="runtime-smoke-") as tmp:
        extract_dir = Path(tmp) / "extracted"
        with zipfile.ZipFile(archive_path, "r") as zf:
            zf.extractall(extract_dir)
        skill_md = extract_dir / "SKILL.md"
        if not skill_md.is_file() or "SKL-STD-001 v1.2.0" not in skill_md.read_text(encoding="utf-8"):
            smoke_status = "FAIL"
            errors.append("Smoke test failed: SKILL.md missing or missing SKL-STD-001 v1.2.0 reference.")
        # Compile-check all Python runtime scripts in isolated extracted dir
        for py_file in sorted(extract_dir.rglob("*.py")):
            proc = subprocess.run(
                [sys.executable, "-m", "py_compile", str(py_file)],
                capture_output=True,
                text=True,
            )
            if proc.returncode != 0:
                smoke_status = "FAIL"
                errors.append(f"Smoke test py_compile failed for {py_file.relative_to(extract_dir)}")
        # Check current JSON files parse cleanly
        for jf in sorted(extract_dir.rglob("*.json")):
            try:
                json.loads(jf.read_text(encoding="utf-8"))
            except Exception as exc:
                smoke_status = "FAIL"
                errors.append(f"Smoke test JSON parse failed for {jf.relative_to(extract_dir)}: {exc}")
        smoke_details.append("Extracted cleanly outside development tree; SKILL.md, JSON schemas, and Python syntax verified.")

    status = "PASS" if not errors else "FAIL"
    return {
        "skill_id": allowlist["skill_id"],
        "skill_version": allowlist["skill_version"],
        "status": status,
        "runtime_validation_status": status,
        "leakage_scan_status": "PASS" if not redacted_findings else "FAIL",
        "smoke_test_status": smoke_status,
        "smoke_details": smoke_details,
        "leakage_scan_limitations": (
            "Pattern-based scan only; may produce false negatives on obfuscated/encoded "
            "data and false positives on documentation examples."
        ),
        "redacted_findings": redacted_findings,
        "errors": errors,
        "host_qualification_status": "NOT_ASSESSED",
        "qualification_status": "NOT_ASSESSED",
        "release_approval_status": "PENDING",
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate Runtime Artifact (SCE-SKL-SEP-001).")
    parser.add_argument("--skill-root", type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument("--runtime-dir", type=Path, default=None)
    args = parser.parse_args(argv)

    result = validate_runtime(args.skill_root, args.runtime_dir)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0 if result["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
