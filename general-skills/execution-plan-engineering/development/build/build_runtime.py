#!/usr/bin/env python3
"""Deterministic Runtime Artifact builder implementing SCE-SKL-SEP-001 v1.0.0."""

from __future__ import annotations

import argparse
import fnmatch
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path
from typing import Any

import jsonschema
import yaml

BUILD_TOOL_VERSION = "1.0.0"
DEFAULT_SOURCE_DATE_EPOCH = 1798761600  # 2027-01-01T00:00:00Z
FIXED_ZIP_DATE = (2027, 1, 1, 0, 0, 0)


class BuildError(RuntimeError):
    """Raised when a mandatory SCE-SKL-SEP-001 build gate fails."""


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


def load_yaml(path: Path) -> dict[str, Any]:
    if not path.is_file():
        raise BuildError(f"Missing required policy file: {path}")
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise BuildError(f"Invalid YAML mapping in: {path}")
    return data


def get_source_revision(skill_root: Path) -> str:
    try:
        out = subprocess.check_output(
            ["git", "-C", str(skill_root), "rev-parse", "HEAD"],
            stderr=subprocess.DEVNULL,
            text=True,
        ).strip()
        if out:
            return out
    except Exception:
        pass
    return "uncommitted-working-tree"


def collect_source_files(
    skill_root: Path,
    ignored_dirs: set[str],
    ignored_suffixes: set[str],
) -> list[str]:
    root_resolved = skill_root.resolve()
    files: list[str] = []
    for dirpath, dirnames, filenames in os.walk(skill_root, followlinks=False):
        dirnames[:] = sorted(d for d in dirnames if d not in ignored_dirs)
        current = Path(dirpath)
        for d in list(dirnames):
            dp = current / d
            if dp.is_symlink():
                raise BuildError(f"Symlink directory not allowed in source tree: {dp.relative_to(skill_root)}")
        for name in sorted(filenames):
            fp = current / name
            rel = fp.relative_to(skill_root).as_posix()
            if ".." in Path(rel).parts:
                raise BuildError(f"Path traversal detected: {rel}")
            if fp.is_symlink():
                target = fp.resolve()
                raise BuildError(
                    f"Symlink not allowed in source tree: {rel} -> {target}"
                )
            try:
                fp.resolve().relative_to(root_resolved)
            except ValueError as exc:
                raise BuildError(f"Path escapes skill root: {rel}") from exc
            if any(name.endswith(sfx) for sfx in ignored_suffixes):
                continue
            files.append(rel)
    return sorted(files)


def classify_file(rel_posix: str, rules: list[dict[str, Any]]) -> dict[str, Any]:
    for rule in rules:
        if match_pattern(rel_posix, rule["pattern"]):
            return rule
    raise BuildError(f"Unclassified file (Unknown File Policy): {rel_posix}")


def compute_canonical_tree_sha256(skill_root: Path, rel_paths: list[str]) -> str:
    h = hashlib.sha256()
    for rel in sorted(rel_paths):
        fp = skill_root / rel
        digest = sha256_file(fp)
        line = f"{digest}  {rel}\n".encode("utf-8")
        h.update(line)
    return h.hexdigest()


def build_runtime(
    skill_root: Path,
    output_dir: Path | None = None,
    source_date_epoch: int | None = None,
) -> dict[str, Any]:
    skill_root = skill_root.resolve()
    epoch = (
        source_date_epoch
        if source_date_epoch is not None
        else int(os.environ.get("SOURCE_DATE_EPOCH", str(DEFAULT_SOURCE_DATE_EPOCH)))
    )

    classification_cfg = load_yaml(skill_root / "packaging" / "file-classification.yaml")
    allowlist_cfg = load_yaml(skill_root / "packaging" / "runtime-allowlist.yaml")
    schema_path = skill_root / "packaging" / "package-contract.schema.json"
    schema = json.loads(schema_path.read_text(encoding="utf-8"))

    skill_id = allowlist_cfg["skill_id"]
    skill_version = allowlist_cfg["skill_version"]
    artifact_name = allowlist_cfg["artifact_name"]
    allowed_classes = set(allowlist_cfg["allowed_classes"])
    excluded_classes = list(allowlist_cfg["excluded_classes"])
    excluded_set = set(excluded_classes)
    forbidden_patterns = list(allowlist_cfg.get("forbidden_path_patterns", []))
    required_files = list(allowlist_cfg["required_files"])

    ignored_dirs = set(classification_cfg.get("ignored_dirs", []))
    ignored_suffixes = set(classification_cfg.get("ignored_suffixes", []))
    rules = list(classification_cfg["rules"])

    # BLD-01 & BLD-02: enumerate and classify every file in source
    source_files = collect_source_files(skill_root, ignored_dirs, ignored_suffixes)
    runtime_entries: list[tuple[str, str]] = []
    for rel in source_files:
        rule = classify_file(rel, rules)
        cls = rule["classification"]
        inc = bool(rule["include_in_runtime"])
        if inc and cls in excluded_set:
            raise BuildError(f"Classification conflict: {rel} is {cls} but include_in_runtime=true")
        if inc and cls not in allowed_classes:
            raise BuildError(f"Classification conflict: {rel} is {cls} which is not in allowed_classes")
        if not inc and cls in allowed_classes:
            # Explicit exclusion overrides allowed class only when documented, flag unexpected conflict
            raise BuildError(f"Policy conflict: {rel} is {cls} but include_in_runtime=false")
        if inc:
            for pat in forbidden_patterns:
                if match_pattern(rel, pat):
                    raise BuildError(f"Forbidden path matched for runtime file {rel} (pattern: {pat})")
            runtime_entries.append((rel, cls))

    runtime_set = {rel for rel, _ in runtime_entries}
    # BLD-03 & BLD-05: verify all required files exist and are included
    missing_required = [r for r in required_files if r not in runtime_set]
    if missing_required:
        raise BuildError(f"Missing required runtime files: {missing_required}")

    # BLD-04: prepare clean output & staging
    dist_runtime = (output_dir if output_dir else (skill_root / "dist" / "runtime")).resolve()
    if dist_runtime.exists():
        shutil.rmtree(dist_runtime)
    dist_runtime.mkdir(parents=True, exist_ok=True)

    source_sha256 = compute_canonical_tree_sha256(skill_root, source_files)
    source_revision = get_source_revision(skill_root)

    with tempfile.TemporaryDirectory(prefix=f"{skill_id}-staging-") as tmp:
        staging = Path(tmp) / skill_id
        staging.mkdir(parents=True, exist_ok=True)

        manifest_files: list[dict[str, Any]] = []
        for rel, cls in sorted(runtime_entries, key=lambda item: item[0]):
            src = skill_root / rel
            dst = staging / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            data = src.read_bytes()
            dst.write_bytes(data)
            os.chmod(dst, 0o644)
            os.utime(dst, (epoch, epoch))
            manifest_files.append(
                {
                    "path": rel,
                    "classification": cls,
                    "sha256": sha256_bytes(data),
                    "size_bytes": len(data),
                }
            )

        # In-archive manifest cannot contain the final zip's own hash (avoid circularity).
        in_archive_manifest = {
            "manifest_version": "1.0.0",
            "skill_id": skill_id,
            "skill_version": skill_version,
            "artifact_type": "runtime",
            "specification_version": classification_cfg["specification_version"],
            "skill_standard_reference": classification_cfg["skill_standard_reference"],
            "source_revision": source_revision,
            "source_sha256_method": "canonical-sorted-tree-sha256",
            "source_sha256": source_sha256,
            "artifact_name": artifact_name,
            "artifact_sha256": "COMPUTED_OUTSIDE_ARCHIVE",
            "build_policy_version": classification_cfg["build_policy_version"],
            "build_tool_version": BUILD_TOOL_VERSION,
            "source_date_epoch": epoch,
            "contract_version": classification_cfg["contract_version"],
            "evaluation_suite_version": classification_cfg["evaluation_suite_version"],
            "gold_standard_version": classification_cfg["gold_standard_version"],
            "files": manifest_files,
            "excluded_classes": excluded_classes,
            "build_status": "PASS",
            "runtime_validation_status": "NOT_ASSESSED",
            "leakage_scan_status": "NOT_ASSESSED",
            "host_qualification_status": "NOT_ASSESSED",
            "qualification_status": "NOT_ASSESSED",
            "release_approval_status": "PENDING",
        }
        jsonschema.validate(instance=in_archive_manifest, schema=schema)

        in_manifest_bytes = (json.dumps(in_archive_manifest, indent=2, ensure_ascii=False) + "\n").encode("utf-8")
        (staging / "runtime-manifest.json").write_bytes(in_manifest_bytes)
        os.chmod(staging / "runtime-manifest.json", 0o644)
        os.utime(staging / "runtime-manifest.json", (epoch, epoch))

        # BLD-07: deterministic zip archive
        archive_path = dist_runtime / artifact_name
        with zipfile.ZipFile(archive_path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
            all_staged = sorted(
                p for p in staging.rglob("*") if p.is_file()
            )
            for fp in all_staged:
                arcname = fp.relative_to(staging).as_posix()
                zi = zipfile.ZipInfo(filename=arcname, date_time=FIXED_ZIP_DATE)
                zi.compress_type = zipfile.ZIP_DEFLATED
                zi.create_system = 3  # Unix
                zi.external_attr = 0o100644 << 16
                zf.writestr(zi, fp.read_bytes())

    artifact_sha256 = sha256_file(archive_path)

    # BLD-10: external runtime-manifest.json with final artifact_sha256 + MANIFEST.sha256 (excluding self)
    external_manifest = dict(in_archive_manifest)
    external_manifest["artifact_sha256"] = artifact_sha256
    jsonschema.validate(instance=external_manifest, schema=schema)

    external_manifest_path = dist_runtime / "runtime-manifest.json"
    external_manifest_bytes = (json.dumps(external_manifest, indent=2, ensure_ascii=False) + "\n").encode("utf-8")
    external_manifest_path.write_bytes(external_manifest_bytes)

    checksums = (
        f"{artifact_sha256}  {artifact_name}\n"
        f"{sha256_bytes(external_manifest_bytes)}  runtime-manifest.json\n"
    )
    (dist_runtime / "MANIFEST.sha256").write_text(checksums, encoding="utf-8")

    return {
        "skill_id": skill_id,
        "skill_version": skill_version,
        "archive_path": str(archive_path),
        "artifact_sha256": artifact_sha256,
        "source_sha256": source_sha256,
        "file_count": len(manifest_files),
        "manifest_path": str(external_manifest_path),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Build deterministic Runtime Artifact (SCE-SKL-SEP-001).")
    parser.add_argument("--skill-root", type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument("--output-dir", type=Path, default=None)
    parser.add_argument("--check-reproducible", action="store_true")
    args = parser.parse_args(argv)

    try:
        first = build_runtime(args.skill_root, args.output_dir)
        if args.check_reproducible:
            with tempfile.TemporaryDirectory(prefix="repro-check-") as tmp:
                second = build_runtime(args.skill_root, Path(tmp) / "runtime")
            if first["artifact_sha256"] != second["artifact_sha256"]:
                raise BuildError(
                    f"Reproducibility check FAILED: {first['artifact_sha256']} != {second['artifact_sha256']}"
                )
            first["reproducible"] = True
        print(json.dumps(first, indent=2, ensure_ascii=False))
        return 0
    except BuildError as exc:
        print(f"BUILD_FAILED: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
