#!/usr/bin/env python3
"""Segment-aware, fail-closed path policy for Execution Safety 3.5.0."""
from __future__ import annotations
import re
from pathlib import Path

OPS = {"CREATE", "MODIFY", "DELETE", "RENAME", "MOVE"}

def normalize_relative(value: str) -> str:
    if not isinstance(value, str) or not value or "\x00" in value or "\\" in value:
        raise ValueError(f"invalid relative path: {value!r}")
    p = Path(value)
    if p.is_absolute() or value.startswith("/") or (len(value) >= 2 and value[1] == ":") or ".." in p.parts:
        raise ValueError(f"unsafe or non-relative path: {value!r}")
    normalized = p.as_posix()
    if normalized in ("", ".") or any(part in ("", ".") for part in normalized.split("/")):
        raise ValueError(f"non-canonical relative path: {value!r}")
    return normalized

def validate_pattern(pattern: str) -> str:
    normalized = normalize_relative(pattern)
    # Globstar must occupy an entire path segment; ambiguous forms are rejected.
    for part in normalized.split("/"):
        if "**" in part and part != "**":
            raise ValueError(f"globstar must be a complete path segment: {pattern!r}")
    try:
        _compile_glob(normalized)
    except re.error as exc:
        raise ValueError(f"invalid glob pattern {pattern!r}: {exc}") from exc
    return normalized

def _segment_regex(segment: str) -> str:
    out = []
    i = 0
    while i < len(segment):
        c = segment[i]
        if c == "*": out.append("[^/]*")
        elif c == "?": out.append("[^/]")
        elif c == "[":
            j = segment.find("]", i + 1)
            if j == -1: out.append(r"\[")
            else:
                stuff = segment[i+1:j]
                if stuff.startswith("!"): stuff = "^" + stuff[1:]
                elif stuff.startswith("^"): stuff = "\\" + stuff
                out.append("[" + stuff + "]"); i = j
        else: out.append(re.escape(c))
        i += 1
    return "".join(out)

def _compile_glob(pattern: str) -> re.Pattern[str]:
    parts = pattern.split("/")
    out = "^"
    for i, part in enumerate(parts):
        if part == "**":
            if i > 0 and parts[i-1] != "**":
                out += "/"
            if i == len(parts) - 1:
                out += r"(?:[^/]+(?:/|$))*"
            else:
                out += r"(?:[^/]+/)*"
        else:
            if i > 0 and parts[i-1] != "**": out += "/"
            out += _segment_regex(part)
    out += "$"
    return re.compile(out)

def glob_regex(pattern: str) -> re.Pattern[str]:
    return _compile_glob(validate_pattern(pattern))

def matches(path: str, patterns: list[str]) -> bool:
    candidate = normalize_relative(path)
    return any(glob_regex(p).fullmatch(candidate) is not None for p in patterns)

def reject_symlink_components(root: Path, relative: str) -> Path:
    normalized = normalize_relative(relative)
    base = root.resolve(strict=True)
    current = base
    for part in normalized.split("/"):
        current = current / part
        try:
            if current.is_symlink():
                raise ValueError(f"symlink path component is forbidden by policy: {relative}")
        except OSError as exc:
            raise ValueError(f"cannot inspect path component {current}: {exc}") from exc
    resolved = (base / normalized).resolve(strict=False)
    if base != resolved and base not in resolved.parents:
        raise ValueError(f"path resolves outside repository root: {relative}")
    return resolved

def policy_check(path: str, operation: str, write_scope: dict, protected_resources: list[dict], *, allow_scope_expansion: bool = False) -> list[str]:
    errors=[]
    try: normalized=normalize_relative(path)
    except ValueError as exc: return [str(exc)]
    operation = operation.upper()
    if operation not in OPS: return [f"unsupported operation: {operation}"]
    permitted = set(write_scope.get("permitted_operations", []))
    if permitted and operation not in permitted:
        errors.append(f"operation is not in permitted_operations: {operation}")
    mode=write_scope.get("mode")
    allow=write_scope.get("allow",[]); deny=write_scope.get("deny",[])
    if mode == "ALLOW_LIST" and not allow_scope_expansion and not matches(normalized, allow):
        errors.append(f"resource is outside ALLOW_LIST: {normalized}")
    elif mode == "EXPLICIT_APPROVAL" and not allow_scope_expansion:
        errors.append(f"resource requires an explicit signed scope grant: {normalized}")
    elif mode not in ("ALLOW_LIST", "DENY_LIST", "EXPLICIT_APPROVAL"):
        errors.append(f"unsupported write_scope mode: {mode!r}")
    if any(matches(normalized,[p]) for p in deny): errors.append(f"resource matches DENY_LIST: {normalized}")
    for item in protected_resources:
        patterns=item.get("path_patterns",[])
        protected_ops=item.get("protected_operations", OPS)
        if operation in protected_ops and patterns and matches(normalized, patterns):
            errors.append(f"resource matches protected resource {item.get('resource_id')}: {normalized}")
    return errors
