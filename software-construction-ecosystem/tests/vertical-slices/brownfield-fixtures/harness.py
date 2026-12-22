from __future__ import annotations

from dataclasses import dataclass
import hashlib
import json
import os
from pathlib import Path
import stat
from typing import Mapping, Sequence


class BaselineRequiredError(RuntimeError):
    pass


class UnsafeWorkspaceError(RuntimeError):
    pass


class StaleBaselineError(RuntimeError):
    pass


@dataclass(frozen=True)
class SnapshotEntry:
    kind: str
    mode: int
    content: bytes = b""


WorkspaceState = tuple[tuple[str, SnapshotEntry], ...]


@dataclass(frozen=True)
class WorkspaceBaseline:
    root: Path
    state: WorkspaceState
    reference: str


def snapshot_workspace(root: Path) -> WorkspaceState:
    root = root.resolve(strict=True)
    if not root.is_dir():
        raise UnsafeWorkspaceError(f"workspace is not a directory: {root}")

    entries: list[tuple[str, SnapshotEntry]] = []
    for path in sorted(root.rglob("*")):
        if path.is_symlink():
            raise UnsafeWorkspaceError(f"symlinks are outside fixture scope: {path}")
        relative = path.relative_to(root).as_posix()
        mode = stat.S_IMODE(path.lstat().st_mode)
        if path.is_dir():
            entries.append((relative, SnapshotEntry("directory", mode)))
        elif path.is_file():
            entries.append((relative, SnapshotEntry("file", mode, path.read_bytes())))
        else:
            raise UnsafeWorkspaceError(f"non-regular workspace entry: {path}")
    return tuple(entries)


def capture_baseline(root: Path) -> WorkspaceBaseline:
    resolved_root = root.resolve(strict=True)
    state = snapshot_workspace(resolved_root)
    digest_input = [
        {
            "path": path,
            "kind": entry.kind,
            "mode": entry.mode,
            "content_sha256": hashlib.sha256(entry.content).hexdigest(),
        }
        for path, entry in state
    ]
    digest = hashlib.sha256(
        json.dumps(digest_input, sort_keys=True, separators=(",", ":")).encode()
    ).hexdigest()
    return WorkspaceBaseline(resolved_root, state, f"sha256:{digest}")


def _validate_target(root: Path, target: str) -> Path:
    relative = Path(target)
    if not target or relative.is_absolute() or any(part in ("", ".", "..") for part in relative.parts):
        raise UnsafeWorkspaceError(f"target must be a safe workspace-relative path: {target!r}")
    destination = root.joinpath(relative)
    if any(part.is_symlink() for part in (root, *destination.parents, destination)):
        raise UnsafeWorkspaceError(f"symlink targets are outside fixture scope: {target}")
    try:
        destination.resolve(strict=False).relative_to(root)
    except ValueError as error:
        raise UnsafeWorkspaceError(f"target escapes workspace: {target}") from error
    return destination


def apply_planned_modifications(
    root: Path,
    planned_changes: Sequence[Mapping[str, str]],
    replacements: Mapping[str, bytes],
    baseline: WorkspaceBaseline | None,
) -> None:
    if baseline is None:
        raise BaselineRequiredError("modifications require a captured existing-workspace baseline")

    resolved_root = root.resolve(strict=True)
    if resolved_root != baseline.root:
        raise UnsafeWorkspaceError("baseline belongs to a different workspace")
    if snapshot_workspace(resolved_root) != baseline.state:
        raise StaleBaselineError("workspace no longer matches its captured baseline")

    targets: list[str] = []
    baseline_entries = dict(baseline.state)
    for change in planned_changes:
        target = change.get("target", "")
        if change.get("action") != "modify":
            raise UnsafeWorkspaceError("fixture accepts only planned modifications")
        if target in targets:
            raise UnsafeWorkspaceError(f"duplicate planned target: {target}")
        targets.append(target)
        destination = _validate_target(resolved_root, target)
        entry = baseline_entries.get(Path(target).as_posix())
        if entry is None or entry.kind != "file" or not destination.is_file():
            raise UnsafeWorkspaceError(f"planned modification must target a baseline file: {target}")
    if set(replacements) != set(targets):
        raise UnsafeWorkspaceError("replacement contents must match the planned targets exactly")

    for target in targets:
        destination = _validate_target(resolved_root, target)
        destination.write_bytes(replacements[target])


def rollback_to_baseline(root: Path, baseline: WorkspaceBaseline) -> None:
    resolved_root = root.resolve(strict=True)
    if resolved_root != baseline.root:
        raise UnsafeWorkspaceError("baseline belongs to a different workspace")

    current = snapshot_workspace(resolved_root)
    if tuple(path for path, _ in current) != tuple(path for path, _ in baseline.state):
        raise UnsafeWorkspaceError("rollback refuses to create or remove workspace entries")

    for relative, entry in baseline.state:
        destination = _validate_target(resolved_root, relative)
        current_entry = dict(current)[relative]
        if entry.kind != current_entry.kind:
            raise UnsafeWorkspaceError(f"rollback refuses to change entry type: {relative}")
        if entry.kind == "file":
            destination.write_bytes(entry.content)
            os.chmod(destination, entry.mode)
    for relative, entry in baseline.state:
        if entry.kind == "directory":
            os.chmod(_validate_target(resolved_root, relative), entry.mode)

    if snapshot_workspace(resolved_root) != baseline.state:
        raise StaleBaselineError("rollback did not restore the exact captured workspace state")
