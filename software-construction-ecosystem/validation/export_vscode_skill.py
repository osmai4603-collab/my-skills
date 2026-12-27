#!/usr/bin/env python3
"""Export the intake skill to VS Code's Copilot project skill location."""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ECOSYSTEM = ROOT / "software-construction-ecosystem"
ROLE = ECOSYSTEM / "roles/delivery-orchestrator"
SKILL = ROLE / "skills/intake-and-scope-framing"
DESTINATION = ROOT / ".github/skills/intake-and-scope-framing"


def expected_files() -> dict[Path, bytes]:
    """Build the exact portable package contents from their source files."""
    files: dict[Path, bytes] = {}

    for source in SKILL.rglob("*"):
        if source.is_file():
            files[source.relative_to(SKILL)] = source.read_bytes()

    skill_entry = Path("SKILL.md")
    text = files[skill_entry].decode("utf-8")
    text = text.replace(
        "../../../../contracts/json-schema/project-discovery-record.schema.json",
        "__PROJECT_DISCOVERY_SCHEMA__",
    )
    text = text.replace("../../profiles/supported-profiles.yaml", "references/role/profiles/supported-profiles.yaml")
    text = text.replace("../../policies/", "references/role/policies/")
    text = text.replace("../../contracts/", "references/role/contracts/")
    text = text.replace("../../tests/acceptance-tests.md", "references/role/tests/acceptance-tests.md")
    text = text.replace(
        "__PROJECT_DISCOVERY_SCHEMA__",
        "references/contracts/json-schema/project-discovery-record.schema.json",
    )
    files[skill_entry] = text.encode("utf-8")

    for directory in ("policies", "contracts"):
        for source in (ROLE / directory).rglob("*"):
            if source.is_file():
                relative = source.relative_to(ROLE)
                files[Path("references/role") / relative] = source.read_bytes()

    extra_files = {
        ROLE / "profiles/supported-profiles.yaml":
            Path("references/role/profiles/supported-profiles.yaml"),
        ROLE / "tests/acceptance-tests.md":
            Path("references/role/tests/acceptance-tests.md"),
        ECOSYSTEM / "contracts/json-schema/project-discovery-record.schema.json":
            Path("references/contracts/json-schema/project-discovery-record.schema.json"),
    }
    for source, relative in extra_files.items():
        files[relative] = source.read_bytes()

    return files


def validate_frontmatter(content: str) -> list[str]:
    lines = content.splitlines()
    errors: list[str] = []
    if not lines or lines[0] != "---":
        return ["SKILL.md must start with YAML frontmatter."]
    try:
        end = lines.index("---", 1)
    except ValueError:
        return ["SKILL.md frontmatter is not closed."]

    frontmatter = lines[1:end]
    name = next((line.partition(":")[2].strip() for line in frontmatter if line.startswith("name:")), "")
    if name != SKILL.name:
        errors.append(f"SKILL.md name must match directory {SKILL.name!r}.")

    description_index = next(
        (index for index, line in enumerate(frontmatter) if line.startswith("description:")),
        None,
    )
    if description_index is None:
        errors.append("SKILL.md must define description.")
    else:
        description_lines = [frontmatter[description_index].partition(":")[2].strip()]
        for line in frontmatter[description_index + 1:]:
            if line and not line[0].isspace():
                break
            description_lines.append(line.strip())
        description = " ".join(part for part in description_lines if part not in {"", ">-", ">", "|"})
        if not description:
            errors.append("SKILL.md description must be non-empty.")
        if len(description) > 1024:
            errors.append("SKILL.md description exceeds 1024 characters.")
    return errors


def validate_package(files: dict[Path, bytes]) -> list[str]:
    errors: list[str] = []
    entry = files.get(Path("SKILL.md"))
    if entry is None:
        return ["Package has no SKILL.md."]
    content = entry.decode("utf-8")
    errors.extend(validate_frontmatter(content))

    for target in re.findall(r"\[[^\]]+\]\(([^)]+)\)", content):
        if target.startswith(("https://", "http://", "mailto:", "#")):
            continue
        relative = Path(target.split("#", 1)[0])
        if relative not in files:
            errors.append(f"Broken relative link in SKILL.md: {target}")
    return errors


def actual_files(directory: Path) -> dict[Path, bytes]:
    if not directory.exists():
        return {}
    return {
        path.relative_to(directory): path.read_bytes()
        for path in directory.rglob("*")
        if path.is_file()
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--write", action="store_true", help="write/update the generated VS Code skill package")
    mode.add_argument("--check", action="store_true", help="fail if the generated package differs from its sources")
    args = parser.parse_args()

    expected = expected_files()
    errors = validate_package(expected)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1

    actual = actual_files(DESTINATION)
    stale = sorted(set(actual) - set(expected))
    if stale:
        print("Unexpected generated package files; remove them explicitly before exporting:", file=sys.stderr)
        print("\n".join(f"  {path}" for path in stale), file=sys.stderr)
        return 1

    if args.write:
        DESTINATION.mkdir(parents=True, exist_ok=True)
        for relative, content in expected.items():
            target = DESTINATION / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            if not target.exists() or target.read_bytes() != content:
                target.write_bytes(content)
        print(f"Exported {len(expected)} files to {DESTINATION.relative_to(ROOT)}")
        return 0

    mismatches = sorted(path for path, content in expected.items() if actual.get(path) != content)
    if mismatches:
        print("VS Code skill package is missing or differs from its sources:", file=sys.stderr)
        print("\n".join(f"  {path}" for path in mismatches), file=sys.stderr)
        return 1

    print(f"VS Code skill package matches all {len(expected)} source and dependency files.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
