#!/usr/bin/env python3
"""Verify immutable release ZIP, installed tree, and Git source identity."""
from __future__ import annotations
import hashlib, subprocess, zipfile
from pathlib import Path, PurePosixPath

IGNORED = {".git", ".venv", "venv", "node_modules", "__pycache__", ".pytest_cache", "dist", "build"}

def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()

def verify_distribution_install(archive: Path, installed_root: Path, expected_sha256: str | None = None) -> tuple[str, int]:
    archive = archive.resolve(); installed_root = installed_root.resolve()
    if not archive.is_file() or not installed_root.is_dir() or installed_root.is_symlink():
        raise ValueError("package ZIP and a non-symlink installed package root must exist")
    package_hash = sha256(archive)
    if expected_sha256 and package_hash.lower() != expected_sha256.lower():
        raise ValueError("supplied package SHA-256 does not match the actual ZIP")
    with zipfile.ZipFile(archive) as zf:
        files = {}
        roots = set()
        for info in zf.infolist():
            name = info.filename
            path = PurePosixPath(name)
            if path.is_absolute() or ".." in path.parts or "\\" in name:
                raise ValueError(f"unsafe archive path: {name}")
            if info.is_dir():
                continue
            if len(path.parts) < 2:
                raise ValueError("distribution ZIP must have one top-level package directory")
            roots.add(path.parts[0])
            rel = PurePosixPath(*path.parts[1:]).as_posix()
            if rel in files:
                raise ValueError(f"duplicate archive path: {rel}")
            files[rel] = hashlib.sha256(zf.read(info)).hexdigest()
        if len(roots) != 1:
            raise ValueError("distribution ZIP must contain exactly one top-level package directory")
    manifest_rel = "MANIFEST.sha256"
    if manifest_rel not in files:
        raise ValueError("distribution ZIP is missing MANIFEST.sha256")
    manifest_path = installed_root / manifest_rel
    if not manifest_path.is_file():
        raise ValueError("installed tree is missing MANIFEST.sha256")
    actual_files = {}
    for p in installed_root.rglob("*"):
        if p.is_symlink():
            raise ValueError(f"installed package must not contain symlinks: {p.relative_to(installed_root)}")
        if not p.is_file():
            continue
        rel_parts = p.relative_to(installed_root).parts
        if any(part in IGNORED for part in rel_parts):
            continue
        actual_files[PurePosixPath(*rel_parts).as_posix()] = sha256(p)
    if set(actual_files) != set(files):
        raise ValueError(f"installed file inventory mismatch; missing={sorted(set(files)-set(actual_files))[:20]}, extra={sorted(set(actual_files)-set(files))[:20]}")
    for rel, expected in files.items():
        if actual_files[rel].lower() != expected.lower():
            raise ValueError(f"installed package file differs from ZIP: {rel}")
    # Manifest must also accurately cover every archive payload except itself.
    parsed = {}
    for line in manifest_path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        digest, rel = line.split("  ", 1)
        if rel in parsed:
            raise ValueError(f"duplicate installed manifest path: {rel}")
        parsed[rel] = digest.lower()
    payload = {k: v for k, v in files.items() if k != manifest_rel}
    if parsed != payload:
        raise ValueError("embedded MANIFEST.sha256 does not exactly match ZIP payload entries")
    return package_hash, len(files)

def verify_git_head(repository: Path, expected_commit: str) -> str:
    if not repository.is_dir():
        raise ValueError("repository template directory does not exist")
    result = subprocess.run(["git", "-C", str(repository.resolve()), "rev-parse", "HEAD"],
                            check=True, capture_output=True, text=True, timeout=30)
    actual = result.stdout.strip().lower()
    if len(actual) not in (40, 64) or any(c not in "0123456789abcdef" for c in actual):
        raise ValueError("Git HEAD returned an invalid immutable commit hash")
    if actual != expected_commit.lower():
        raise ValueError(f"repository commit mismatch: expected {expected_commit}, actual {actual}")
    return actual
