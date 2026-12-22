"""Executable contract checks for every packaged positive example."""
from __future__ import annotations

import json
from pathlib import Path

import jsonschema

ROOT = Path(__file__).resolve().parents[1]
SCHEMAS = ROOT / "contracts" / "json-schema"
EXAMPLES = ROOT / "contracts" / "examples"


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def schema_for_example(example: Path) -> Path:
    """Resolve an example to its exact schema, then longest valid prefix."""
    stem = example.name.removesuffix(".example.json")
    exact = SCHEMAS / f"{stem}.schema.json"
    if exact.is_file():
        return exact

    candidates = [
        path
        for path in SCHEMAS.glob("*.schema.json")
        if stem.startswith(path.name.removesuffix(".schema.json") + "-")
    ]
    if not candidates:
        raise AssertionError(f"No schema maps to example {example.relative_to(ROOT)}")
    return max(candidates, key=lambda path: len(path.name))


def test_every_packaged_example_validates_against_its_schema():
    examples = sorted(EXAMPLES.glob("*.example.json"))
    assert examples, "No contract examples were found; this test must not pass vacuously"

    validated = []
    checked_schemas: set[Path] = set()
    for example in examples:
        schema_path = schema_for_example(example)
        schema = load(schema_path)
        if schema_path not in checked_schemas:
            jsonschema.Draft202012Validator.check_schema(schema)
            checked_schemas.add(schema_path)
        jsonschema.Draft202012Validator(schema).validate(load(example))
        validated.append(example.name)

    assert len(validated) == len(examples), (
        f"Validated {len(validated)} of {len(examples)} packaged examples"
    )


def test_context_profile_schema_valid_for_every_skill_profile():
    schema = load(ROOT / "contracts" / "json-schema" / "context-profile-v2.schema.json")
    jsonschema.Draft202012Validator.check_schema(schema)
    profile_files = sorted((ROOT / "skills").glob("*/profiles/*.profile.json"))
    assert profile_files, "No skill Context Profiles were found"

    for profile_path in profile_files:
        profile = load(profile_path)
        try:
            jsonschema.Draft202012Validator(schema).validate(profile)
        except jsonschema.ValidationError as exc:
            raise AssertionError(f"Invalid profile {profile_path.relative_to(ROOT)}: {exc.message}") from exc


def test_context_profile_registry_is_strict_and_unique():
    registry_schema = load(ROOT / "contracts" / "json-schema" / "context-profile-registry.schema.json")
    jsonschema.Draft202012Validator.check_schema(registry_schema)
    registry = load(ROOT / "contracts" / "context-profile-registry.json")
    jsonschema.Draft202012Validator(registry_schema).validate(registry)

    keys = [
        (profile["profile_id"], profile["profile_version"])
        for profile in registry["profiles"]
    ]
    assert len(keys) == len(set(keys)), "Registry contains duplicate profile identity/version pairs"

    known_ids = {profile["profile_id"] for profile in registry["profiles"]}
    for profile in registry["profiles"]:
        for incompatible in profile["incompatible_with"]:
            assert incompatible in known_ids, (
                f"Unknown incompatible profile {incompatible} in {profile['profile_id']}"
            )
            counterpart = next(item for item in registry["profiles"] if item["profile_id"] == incompatible)
            assert profile["profile_id"] in counterpart["incompatible_with"], (
                f"Incompatibility must be symmetric: {profile['profile_id']} / {incompatible}"
            )
