from __future__ import annotations

import json
from pathlib import Path

from profile_resolution import resolve_profiles

ROOT = Path(__file__).resolve().parents[1]


def load_registry():
    return json.loads((ROOT / "contracts/context-profile-registry.json").read_text(encoding="utf-8"))


def test_unknown_profile_fails_closed():
    result = resolve_profiles(load_registry(), ["software-construction.profile-does-not-exist"])
    assert result["resolution_status"] == "profile-not-determined"
    assert "Unknown or ambiguous" in result["rationale"]


def test_draft_or_unassessed_profile_is_not_operationally_supported():
    registry = load_registry()
    profile = registry["profiles"][0]
    result = resolve_profiles(registry, [{"profile_id": profile["profile_id"], "profile_version": profile["profile_version"]}])
    assert result["resolution_status"] == "profile-not-determined"
    assert result["effective_constraints"] == []


def test_explicit_incompatibility_blocks_before_support_check():
    registry = {"profiles": [
        {"profile_id": "test.greenfield", "profile_version": "1.0.0", "dimension": "lifecycle",
         "status": "draft", "validation_status": "not_assessed", "incompatible_with": ["test.brownfield"], "compatible_with": [], "mandatory_constraints": []},
        {"profile_id": "test.brownfield", "profile_version": "1.0.0", "dimension": "lifecycle",
         "status": "draft", "validation_status": "not_assessed", "incompatible_with": ["test.greenfield"], "compatible_with": [], "mandatory_constraints": []}
    ]}
    result = resolve_profiles(registry, ["test.greenfield", "test.brownfield"])
    assert result["resolution_status"] == "conflict-blocked"
    assert result["conflicts"]


def test_supported_profiles_compose_all_mandatory_constraints():
    registry = {"profiles": [
        {"profile_id": "test.product", "profile_version": "1.0.0", "dimension": "product_workload",
         "status": "active", "validation_status": "supported", "incompatible_with": [], "compatible_with": [], "mandatory_constraints": ["audit", "no-secrets"]},
        {"profile_id": "test.environment", "profile_version": "1.0.0", "dimension": "environment",
         "status": "active", "validation_status": "supported", "incompatible_with": [], "compatible_with": [], "mandatory_constraints": ["no-secrets", "approval"]}
    ]}
    result = resolve_profiles(registry, ["test.product", "test.environment"])
    assert result["resolution_status"] == "resolved"
    assert result["effective_constraints"] == ["approval", "audit", "no-secrets"]


def test_same_dimension_requires_reciprocal_compatibility():
    registry = {"profiles": [
        {"profile_id": "test.react", "profile_version": "1.0.0", "dimension": "technology",
         "status": "active", "validation_status": "supported", "incompatible_with": [], "compatible_with": [], "mandatory_constraints": ["react"]},
        {"profile_id": "test.vue", "profile_version": "1.0.0", "dimension": "technology",
         "status": "active", "validation_status": "supported", "incompatible_with": [], "compatible_with": [], "mandatory_constraints": ["vue"]}
    ]}
    result = resolve_profiles(registry, ["test.react", "test.vue"])
    assert result["resolution_status"] == "profile-not-determined"
    assert "Same-dimension" in result["unresolved_conflicts"][0]


def test_same_dimension_can_compose_only_when_compatibility_is_reciprocal():
    registry = {"profiles": [
        {"profile_id": "test.react", "profile_version": "1.0.0", "dimension": "technology",
         "status": "active", "validation_status": "supported", "incompatible_with": [], "compatible_with": ["test.react-plus"], "mandatory_constraints": ["react"]},
        {"profile_id": "test.react-plus", "profile_version": "1.0.0", "dimension": "technology",
         "status": "active", "validation_status": "supported", "incompatible_with": [], "compatible_with": ["test.react"], "mandatory_constraints": ["strict-types"]}
    ]}
    result = resolve_profiles(registry, ["test.react", "test.react-plus"])
    assert result["resolution_status"] == "resolved"
    assert result["effective_constraints"] == ["react", "strict-types"]


def test_exact_profile_version_is_required_when_id_is_ambiguous():
    registry = {"profiles": [
        {"profile_id": "test.platform", "profile_version": "1.0.0", "dimension": "technology", "status": "active", "validation_status": "supported", "incompatible_with": [], "compatible_with": [], "mandatory_constraints": ["v1"]},
        {"profile_id": "test.platform", "profile_version": "2.0.0", "dimension": "technology", "status": "active", "validation_status": "supported", "incompatible_with": [], "compatible_with": [], "mandatory_constraints": ["v2"]}
    ]}
    ambiguous = resolve_profiles(registry, ["test.platform"])
    explicit = resolve_profiles(registry, [{"profile_id": "test.platform", "profile_version": "2.0.0"}])
    assert ambiguous["resolution_status"] == "profile-not-determined"
    assert explicit["resolution_status"] == "resolved"
    assert explicit["effective_constraints"] == ["v2"]


def test_duplicate_selection_is_blocked():
    registry = {"profiles": [{
        "profile_id": "test.one", "profile_version": "1.0.0", "dimension": "environment",
        "status": "active", "validation_status": "supported", "incompatible_with": [], "compatible_with": [], "mandatory_constraints": []
    }]}
    result = resolve_profiles(registry, ["test.one", "test.one"])
    assert result["resolution_status"] == "conflict-blocked"
    assert "Duplicate" in result["conflicts"][0]


def test_malformed_explicit_profile_version_fails_closed():
    registry = {"profiles": [{
        "profile_id": "test.platform", "profile_version": "1.0.0", "dimension": "technology",
        "status": "active", "validation_status": "supported", "incompatible_with": [],
        "compatible_with": [], "mandatory_constraints": ["supported-platform"]
    }]}
    result = resolve_profiles(registry, [{"profile_id": "test.platform", "profile_version": 1}])
    assert result["resolution_status"] == "profile-not-determined"
    assert result["effective_constraints"] == []
    assert result["unresolved_conflicts"]


def test_conflicting_profile_version_aliases_fail_closed():
    registry = {"profiles": [{
        "profile_id": "test.platform", "profile_version": "1.0.0", "dimension": "technology",
        "status": "active", "validation_status": "supported", "incompatible_with": [],
        "compatible_with": [], "mandatory_constraints": ["supported-platform"]
    }]}
    result = resolve_profiles(registry, [{"profile_id": "test.platform", "profile_version": "1.0.0", "version": "2.0.0"}])
    assert result["resolution_status"] == "profile-not-determined"
    assert result["effective_constraints"] == []


def test_multiple_versions_of_same_profile_cannot_compose():
    registry = {"profiles": [
        {"profile_id": "test.platform", "profile_version": "1.0.0", "dimension": "technology",
         "status": "active", "validation_status": "supported", "incompatible_with": [],
         "compatible_with": ["test.platform"], "mandatory_constraints": ["v1"]},
        {"profile_id": "test.platform", "profile_version": "2.0.0", "dimension": "technology",
         "status": "active", "validation_status": "supported", "incompatible_with": [],
         "compatible_with": ["test.platform"], "mandatory_constraints": ["v2"]}
    ]}
    result = resolve_profiles(registry, [
        {"profile_id": "test.platform", "profile_version": "1.0.0"},
        {"profile_id": "test.platform", "profile_version": "2.0.0"}
    ])
    assert result["resolution_status"] == "conflict-blocked"
    assert any("Multiple versions" in conflict for conflict in result["conflicts"])
    assert result["effective_constraints"] == []
