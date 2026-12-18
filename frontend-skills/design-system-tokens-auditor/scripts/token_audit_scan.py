#!/usr/bin/env python3
"""Static triage scanner for design-token candidates.

This tool is intentionally heuristic. Its output is not a conformance report and
must be reviewed in source context before creating audit findings.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any, Iterable

VERSION = "1.0.0"
TEXT_EXTENSIONS = {
    ".css", ".scss", ".sass", ".less", ".html", ".htm", ".vue", ".svelte",
    ".js", ".jsx", ".mjs", ".cjs", ".ts", ".tsx", ".json", ".jsonc",
    ".yaml", ".yml", ".dart", ".swift", ".kt", ".kts", ".xml", ".gradle",
    ".md", ".txt",
}
DEFAULT_EXCLUDED_DIRS = {
    ".git", ".hg", ".svn", "node_modules", "vendor", "dist", "build",
    "coverage", ".next", ".nuxt", ".output", ".venv", "venv", "Pods",
    ".gradle", "DerivedData", "target", "bin", "obj",
}
COLOR_RE = re.compile(
    r"(?i)(?<![\w-])(?:#[0-9a-f]{3,4}\b|#[0-9a-f]{6}(?:[0-9a-f]{2})?\b|"
    r"(?:rgb|rgba|hsl|hsla|hwb|lab|lch|oklab|oklch|color)\(\s*[^)]{1,100}\))"
)
DIMENSION_RE = re.compile(r"(?<![\w.-])(?:-?\d+(?:\.\d+)?)(?:px|rem|em|pt|dp|sp|vw|vh|vmin|vmax|ch|ex|ms|s|%)(?![\w-])", re.I)
NUMBER_RE = re.compile(r"(?<![\w.-])-?\d+(?:\.\d+)?(?![\w.-])")
PROPERTY_RE = re.compile(
    r"(?i)(?:^|[;{,\s])(?:--[\w-]+|"
    r"(?:padding(?:-[\w-]+)?|margin(?:-[\w-]+)?|gap|row-gap|column-gap|"
    r"inset(?:-[\w-]+)?|top|right|bottom|left|width|height|min-width|max-width|"
    r"min-height|max-height|inline-size|block-size|border(?:-[\w-]+)?|outline(?:-[\w-]+)?|"
    r"outline-width|outline-offset|font-family|font-size|font-weight|line-height|letter-spacing|"
    r"stroke-width|box-shadow|text-shadow|filter|backdrop-filter|opacity|"
    r"z-index|transition-duration|transition-delay|animation-duration|"
    r"animation-delay|transform|translate|rotate|scale))\s*:\s*([^;}]*)"
)
REFERENCE_RE = re.compile(r"\{([^{}]+)\}")
TOKEN_FILE_HINTS = ("token", "theme", "design-system", "design_system", "style-dictionary")


def _strip_comments_preserve_lines(text: str, suffix: str) -> str:
    """Remove common comments without changing line count; deliberately not a full parser."""
    lines = text.splitlines(keepends=True)
    out: list[str] = []
    in_block = False
    for line in lines:
        current = line
        if suffix in {".css", ".scss", ".sass", ".less", ".js", ".jsx", ".mjs", ".cjs", ".ts", ".tsx", ".kt", ".kts", ".swift", ".java"}:
            pieces: list[str] = []
            i = 0
            while i < len(current):
                if in_block:
                    end = current.find("*/", i)
                    if end == -1:
                        pieces.append("\n" if current.endswith("\n") else "")
                        i = len(current)
                    else:
                        in_block = False
                        i = end + 2
                    continue
                if current.startswith("/*", i):
                    in_block = True
                    i += 2
                    continue
                if current.startswith("//", i):
                    # Keep protocol URLs and simple slash sequences in strings conservatively.
                    if i == 0 or current[:i].rstrip().endswith((":", "=", "'", '"', "(`")):
                        pieces.append(current[i:])
                        i = len(current)
                    else:
                        pieces.append("\n" if current.endswith("\n") else "")
                        i = len(current)
                    continue
                pieces.append(current[i])
                i += 1
            out.append("".join(pieces))
        elif suffix in {".xml", ".html", ".htm", ".vue", ".svelte"}:
            out.append(re.sub(r"<!--.*?-->", lambda m: "\n" * m.group(0).count("\n"), current))
        else:
            out.append(current)
    return "".join(out)


def _guess_file_role(path: Path, line: str) -> str:
    lowered = str(path).lower()
    if any(hint in lowered for hint in TOKEN_FILE_HINTS):
        return "possible-token-source"
    if re.search(r"--[\w-]+\s*:", line) and (":root" in lowered or path.suffix.lower() in {".css", ".scss"}):
        return "possible-token-definition"
    if any(part in lowered for part in ("component", "screen", "page", "view", "widget")):
        return "possible-consumer"
    return "unknown-role"


def scan_direct_value_candidates(path: Path, text: str) -> list[dict[str, Any]]:
    suffix = path.suffix.lower()
    cleaned = _strip_comments_preserve_lines(text, suffix)
    candidates: list[dict[str, Any]] = []
    for line_number, line in enumerate(cleaned.splitlines(), start=1):
        if not line.strip():
            continue
        role = _guess_file_role(path, line)
        seen: set[tuple[str, str, int]] = set()
        for match in COLOR_RE.finditer(line):
            key = ("color", match.group(0), match.start())
            if key in seen:
                continue
            seen.add(key)
            candidates.append({
                "kind": "color",
                "value": match.group(0),
                "line": line_number,
                "column": match.start() + 1,
                "context": line.strip()[:240],
                "file_role_guess": role,
                "review_required": True,
            })
        for prop_match in PROPERTY_RE.finditer(line):
            property_name = prop_match.group(0).split(":", 1)[0].strip(" ;{,").lower()
            value_part = prop_match.group(1)
            value_start = prop_match.start(1)
            # Units are candidates only when they appear in a recognized design property.
            for dim_match in DIMENSION_RE.finditer(value_part):
                key = ("dimension", dim_match.group(0), value_start + dim_match.start())
                if key in seen:
                    continue
                seen.add(key)
                candidates.append({
                    "kind": "dimension",
                    "property": property_name,
                    "value": dim_match.group(0),
                    "line": line_number,
                    "column": value_start + dim_match.start() + 1,
                    "context": line.strip()[:240],
                    "file_role_guess": role,
                    "review_required": True,
                })
            # Unitless opacity and z-index are common. Only capture explicit scalar values.
            if property_name in {"opacity", "z-index", "line-height", "font-weight"}:
                for num_match in NUMBER_RE.finditer(value_part):
                    number = num_match.group(0)
                    if number == "0" and property_name != "z-index":
                        continue
                    key = ("scalar", number, value_start + num_match.start())
                    if key in seen:
                        continue
                    seen.add(key)
                    candidates.append({
                        "kind": "scalar",
                        "property": property_name,
                        "value": number,
                        "line": line_number,
                        "column": value_start + num_match.start() + 1,
                        "context": line.strip()[:240],
                        "file_role_guess": role,
                        "review_required": True,
                    })
    return candidates


def _walk_json_tokens(node: Any, path_parts: list[str], inherited_type: str | None,
                      file_name: str, tokens: list[dict[str, Any]]) -> None:
    if not isinstance(node, dict):
        return
    current_type = node.get("$type", inherited_type)
    if "$value" in node:
        token_path = ".".join(path_parts) if path_parts else "<root>"
        tokens.append({
            "path": token_path,
            "file": file_name,
            "type": current_type,
            "value": node.get("$value"),
            "deprecated": node.get("$deprecated", False),
            "description": node.get("$description"),
        })
        # A node containing $value is treated as a token; do not recursively treat its children as groups.
        return
    for key, value in node.items():
        if key.startswith("$"):
            continue
        _walk_json_tokens(value, path_parts + [key], current_type, file_name, tokens)


def _strings_in_value(value: Any) -> Iterable[str]:
    if isinstance(value, str):
        yield value
    elif isinstance(value, list):
        for item in value:
            yield from _strings_in_value(item)
    elif isinstance(value, dict):
        for item in value.values():
            yield from _strings_in_value(item)


def analyze_dtcg_json(json_paths: list[Path]) -> dict[str, Any]:
    tokens: list[dict[str, Any]] = []
    parse_errors: list[dict[str, str]] = []
    for path in json_paths:
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
            _walk_json_tokens(data, [], None, str(path), tokens)
        except (OSError, UnicodeError, json.JSONDecodeError) as exc:
            parse_errors.append({"file": str(path), "error": str(exc)})

    path_index: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for token in tokens:
        path_index[token["path"]].append(token)

    duplicate_paths = [
        {"path": token_path, "files": [t["file"] for t in entries]}
        for token_path, entries in path_index.items() if len(entries) > 1
    ]

    references: list[dict[str, str]] = []
    for token in tokens:
        for value_text in _strings_in_value(token.get("value")):
            for ref_match in REFERENCE_RE.finditer(value_text):
                target = ref_match.group(1).strip()
                # This lightweight resolver intentionally supports only simple dot-path references.
                if not target or "/" in target or "#" in target:
                    continue
                references.append({"from": token["path"], "to": target, "file": token["file"]})

    unresolved: list[dict[str, str]] = []
    graph: dict[str, list[str]] = defaultdict(list)
    for ref in references:
        graph[ref["from"]].append(ref["to"])
        if ref["to"] not in path_index:
            unresolved.append(ref)

    # Report cycles only when the referenced paths exist in the scanned token set.
    cycle_paths: set[tuple[str, ...]] = set()
    visiting: list[str] = []
    visited: set[str] = set()

    def dfs(node: str) -> None:
        if node in visiting:
            idx = visiting.index(node)
            cycle = tuple(visiting[idx:] + [node])
            # canonicalize rotation while retaining direction
            body = cycle[:-1]
            if body:
                rotations = [body[i:] + body[:i] for i in range(len(body))]
                canonical = min(rotations)
                cycle_paths.add(tuple(canonical + (canonical[0],)))
            return
        if node in visited:
            return
        visiting.append(node)
        for nxt in graph.get(node, []):
            if nxt in path_index:
                dfs(nxt)
        visiting.pop()
        visited.add(node)

    for token_path in path_index:
        dfs(token_path)

    return {
        "token_count": len(tokens),
        "tokens": tokens,
        "potential_duplicate_paths": duplicate_paths,
        "references": references,
        "unresolved_references": unresolved,
        "circular_references": [list(cycle) for cycle in sorted(cycle_paths)],
        "parse_errors": parse_errors,
        "limitations": [
            "تحليل JSON بسيط وليس DTCG validator كاملًا.",
            "حل المراجع محدود بصيغة dot-path داخل الملفات الممررة؛ لا يغطي JSON Pointer أو Resolver Module كاملًا.",
            "الرموز غير المستخدمة لا يمكن إثباتها دون فحص المستهلكات ومسار التحويل.",
        ],
    }


def _iter_files(inputs: list[Path], excluded_dirs: set[str], max_files: int) -> tuple[list[Path], list[str]]:
    files: list[Path] = []
    errors: list[str] = []
    seen: set[Path] = set()
    for item in inputs:
        if not item.exists():
            errors.append(f"Input does not exist: {item}")
            continue
        candidates = [item] if item.is_file() else item.rglob("*")
        for path in candidates:
            if not path.is_file():
                continue
            if any(part in excluded_dirs for part in path.parts):
                continue
            if path.suffix.lower() not in TEXT_EXTENSIONS:
                continue
            resolved = path.resolve()
            if resolved in seen:
                continue
            if len(files) >= max_files:
                errors.append(f"Stopped at --max-files={max_files}; inventory may be incomplete.")
                return files, errors
            seen.add(resolved)
            files.append(path)
    return sorted(files), errors


def run_scan(inputs: list[Path], excluded_dirs: set[str], max_files: int) -> dict[str, Any]:
    files, inventory_warnings = _iter_files(inputs, excluded_dirs, max_files)
    analyzed: list[str] = []
    skipped: list[dict[str, str]] = []
    scan_errors: list[dict[str, str]] = []
    candidates: list[dict[str, Any]] = []
    json_paths: list[Path] = []

    for path in files:
        try:
            raw = path.read_bytes()
            if b"\x00" in raw[:4096]:
                skipped.append({"file": str(path), "reason": "binary-like content"})
                continue
            text = raw.decode("utf-8")
            analyzed.append(str(path))
            candidates.extend({"file": str(path), **item} for item in scan_direct_value_candidates(path, text))
            if path.suffix.lower() == ".json":
                json_paths.append(path)
        except (OSError, UnicodeError) as exc:
            scan_errors.append({"file": str(path), "error": str(exc)})

    kind_counts = Counter(item["kind"] for item in candidates)
    return {
        "scanner": {"name": "design-system-tokens-auditor static triage scanner", "version": VERSION},
        "notice": "Candidates only. Regex-based scan; review source context and project policy before creating findings.",
        "inventory": {
            "discovered_text_files": len(files),
            "analyzed_files": len(analyzed),
            "skipped_files": skipped,
            "scan_errors": scan_errors,
            "inventory_warnings": inventory_warnings,
            "analyzed_file_paths": analyzed,
        },
        "direct_value_candidates": candidates,
        "candidate_counts_by_kind": dict(kind_counts),
        "json_token_analysis": analyze_dtcg_json(json_paths),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="+", help="Files/directories to scan")
    parser.add_argument("--out", help="Write JSON report to this path (default: stdout)")
    parser.add_argument("--max-files", type=int, default=20000, help="Safety cap on discovered text files")
    parser.add_argument("--exclude-dir", action="append", default=[], help="Directory basename to exclude; may repeat")
    args = parser.parse_args(argv)

    if args.max_files < 1:
        parser.error("--max-files must be >= 1")

    excluded = DEFAULT_EXCLUDED_DIRS | set(args.exclude_dir)
    report = run_scan([Path(p) for p in args.paths], excluded, args.max_files)
    output = json.dumps(report, ensure_ascii=False, indent=2)
    if args.out:
        try:
            Path(args.out).write_text(output + "\n", encoding="utf-8")
        except OSError as exc:
            print(f"Cannot write output: {exc}", file=sys.stderr)
            return 2
    else:
        print(output)

    if report["inventory"]["scan_errors"]:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
