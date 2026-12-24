from __future__ import annotations

import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]


def _skill_files() -> list[Path]:
    return sorted(list((ROOT / "skills").glob("*/SKILL.md")) + list((ROOT / "roles").glob("*/skills/*/SKILL.md")))


def test_all_skill_definition_files_have_arabic_content() -> None:
    files = _skill_files()
    assert len(files) == 80
    for path in files:
        content = path.read_text(encoding="utf-8")
        assert re.search(r"[\u0600-\u06ff]", content), f"missing Arabic text: {path}"
        assert re.search(r"^#\s+[^\n]*[\u0600-\u06ff]", content, re.MULTILINE), f"missing Arabic title: {path}"


def test_localization_catalog_covers_all_skill_definitions() -> None:
    catalog_path = ROOT / "localization" / "ar" / "skill-catalog.yaml"
    catalog = yaml.safe_load(catalog_path.read_text(encoding="utf-8"))
    assert catalog["locale"] == "ar"
    assert catalog["release"] == "2.2.0"
    assert catalog["skill_definition_count"] == 80
    items = catalog["items"]
    assert len(items) == 80
    assert len({item["skill_id"] for item in items}) == 80
    assert len({item["source_path"] for item in items}) == 80
    for item in items:
        assert item["language"] == "ar"
        assert (ROOT / item["source_path"]).is_file()
        assert re.search(r"[\u0600-\u06ff]", item["arabic_title"])


def test_all_role_skill_indexes_resolve_to_arabic_skill_files() -> None:
    role_indexes = sorted((ROOT / "roles").glob("*/skills/_index.yaml"))
    seen: set[str] = set()
    for index_path in role_indexes:
        data = yaml.safe_load(index_path.read_text(encoding="utf-8"))
        for skill in data.get("skills", []):
            assert skill["skill_id"] not in seen
            seen.add(skill["skill_id"])
            skill_file = index_path.parent.parent / skill["path"] / "SKILL.md"
            assert skill_file.is_file(), f"missing skill definition: {skill_file}"
            content = skill_file.read_text(encoding="utf-8")
            assert re.search(r"[\u0600-\u06ff]", content), f"not localized: {skill_file}"


def test_ecosystem_release_version_is_2_4_0() -> None:
    assert (ROOT / "VERSION").read_text(encoding="utf-8").strip() == "2.4.0"
