"""Deterministic, fail-closed Context Profile composition for the packaged registry.

This module is a reference resolver, not an authorization service. Callers may
select a profile by ID only when exactly one version is present, or by an exact
(profile_id, profile_version) pair when multiple versions exist.
"""
from __future__ import annotations

from collections.abc import Iterable, Mapping
from typing import Any


def _normalise_selector(selector: str | Mapping[str, str]) -> tuple[str, str | None]:
    if isinstance(selector, str):
        return selector, None
    if isinstance(selector, Mapping):
        profile_id = selector.get("profile_id")
        if not isinstance(profile_id, str) or not profile_id:
            return "", None

        has_profile_version = "profile_version" in selector
        has_alias_version = "version" in selector
        profile_version = selector.get("profile_version")
        alias_version = selector.get("version")

        # A malformed or contradictory explicit version must never silently
        # degrade to ID-only selection, even when the ID currently has one version.
        for present, value in (
            (has_profile_version, profile_version),
            (has_alias_version, alias_version),
        ):
            if present and (not isinstance(value, str) or not value):
                return "", None
        if has_profile_version and has_alias_version and profile_version != alias_version:
            return "", None

        requested_version = profile_version if has_profile_version else alias_version if has_alias_version else None
        return profile_id, requested_version
    return "", None


def _result(
    status: str,
    selected: list[dict[str, Any]],
    *,
    conflicts: list[str] | None = None,
    unresolved: list[str] | None = None,
    constraints: list[str] | None = None,
    rationale: str,
) -> dict[str, Any]:
    return {
        "resolution_status": status,
        "selected_profiles": [
            {"profile_id": item["profile_id"], "version": item["profile_version"], "dimension": item["dimension"]}
            for item in selected
        ],
        "conflicts": sorted(set(conflicts or [])),
        "unresolved_conflicts": sorted(set(unresolved or [])),
        "effective_constraints": sorted(set(constraints or [])),
        "rationale": rationale,
    }


def resolve_profiles(
    registry: Mapping[str, Any],
    selected_profile_ids: Iterable[str | Mapping[str, str]],
) -> dict[str, Any]:
    """Resolve explicit selectors without guessing versions or compatibility.

    Rules:
    - Unknown or version-ambiguous selectors fail closed.
    - Explicit incompatibilities block even if a Profile is still a draft.
    - Multiple Profiles in the same dimension require reciprocal explicit
      compatibility; order is never used as an implicit precedence rule.
    - Draft, inactive or unassessed Profiles cannot authorize supported work.
    - Mandatory constraints are combined as a logical conjunction (union of
      every selected Profile's mandatory constraints); no Profile can weaken
      another Profile's constraints.
    """
    selectors = list(selected_profile_ids)
    if not selectors:
        return _result(
            "profile-not-determined", [],
            rationale="No Context Profile was selected; applicability cannot be determined.",
        )

    by_id: dict[str, list[dict[str, Any]]] = {}
    for profile in registry.get("profiles", []):
        by_id.setdefault(profile.get("profile_id", ""), []).append(profile)

    selected: list[dict[str, Any]] = []
    unknown: list[str] = []
    for selector in selectors:
        profile_id, requested_version = _normalise_selector(selector)
        if not profile_id:
            unknown.append(repr(selector))
            continue
        matches = by_id.get(profile_id, [])
        if requested_version is not None:
            matches = [item for item in matches if item.get("profile_version") == requested_version]
        if len(matches) != 1:
            label = f"{profile_id}@{requested_version}" if requested_version else profile_id
            unknown.append(label)
        else:
            selected.append(matches[0])

    if unknown:
        return _result(
            "profile-not-determined", selected,
            unresolved=[f"Unknown or ambiguous Profile selector: {item}" for item in unknown],
            rationale="Unknown or ambiguous, missing-version or non-unique Profile selectors cannot be resolved safely.",
        )

    selected_keys = [(item["profile_id"], item["profile_version"]) for item in selected]
    duplicate_versions = sorted({
        f"{profile_id}@{version}"
        for profile_id, version in selected_keys
        if selected_keys.count((profile_id, version)) > 1
    })
    selected_profile_ids = [item["profile_id"] for item in selected]
    multiple_versions = sorted({
        profile_id for profile_id in selected_profile_ids
        if selected_profile_ids.count(profile_id) > 1
    })
    if duplicate_versions or multiple_versions:
        duplicate_messages = [f"Duplicate Profile selection: {item}" for item in duplicate_versions]
        duplicate_messages.extend(
            f"Multiple versions of the same Profile cannot be selected together: {profile_id}"
            for profile_id in multiple_versions
        )
        return _result(
            "conflict-blocked", selected,
            conflicts=duplicate_messages,
            rationale="A Profile identity may be selected once; multiple versions cannot compose in one resolution record.",
        )

    selected_ids = set(selected_profile_ids)
    conflicts: set[str] = set()
    for profile in selected:
        for incompatible_id in profile.get("incompatible_with", []):
            if incompatible_id in selected_ids:
                conflicts.add(" <-> ".join(sorted((profile["profile_id"], incompatible_id))))

    if conflicts:
        return _result(
            "conflict-blocked", selected, conflicts=list(conflicts),
            rationale="Explicitly incompatible Profiles were selected together; affected work is blocked.",
        )

    # Same-dimension profiles are not assumed compatible. Both sides must
    # explicitly declare the other; missing declarations remain unresolved.
    unresolved_pairs: list[str] = []
    for index, left in enumerate(selected):
        for right in selected[index + 1:]:
            if left.get("dimension") != right.get("dimension"):
                continue
            left_id, right_id = left["profile_id"], right["profile_id"]
            reciprocal = (
                right_id in left.get("compatible_with", [])
                and left_id in right.get("compatible_with", [])
            )
            if not reciprocal:
                unresolved_pairs.append(
                    f"Same-dimension compatibility not explicitly established: {left_id} / {right_id}"
                )

    if unresolved_pairs:
        return _result(
            "profile-not-determined", selected, unresolved=unresolved_pairs,
            rationale="Same-dimension Profile composition requires explicit reciprocal compatibility; no precedence is inferred.",
        )

    unsupported = [
        f"{item['profile_id']}@{item['profile_version']}"
        for item in selected
        if item.get("status") != "active" or item.get("validation_status") != "supported"
    ]
    if unsupported:
        return _result(
            "profile-not-determined", selected,
            unresolved=[f"Profile is draft, inactive, conditional or unassessed: {item}" for item in unsupported],
            rationale="Profiles must be active and independently supported before they can be selected operationally.",
        )

    mandatory_constraints = [
        constraint
        for item in selected
        for constraint in item.get("mandatory_constraints", [])
    ]
    return _result(
        "resolved", selected, constraints=mandatory_constraints,
        rationale="All selected Profiles are active and supported; all mandatory constraints are retained conjunctively.",
    )
