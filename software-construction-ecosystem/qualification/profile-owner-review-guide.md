# Context Profile Owner Review Guide — v1.0.0

## Baseline result

Static qualification for Ecosystem v0.8.0 covered all **110 local Profile files / 105 unique Profile identities**. It passed schema, source-path, owner and registry consistency. The resolver was exercised against **105 single selections and all 5,460 unordered pairs**. No unassessed Profile resolved operationally; 3 explicit incompatible pairs were blocked and the remaining 5,457 pairs remained not determined.

This does **not** establish semantic correctness or operational support. All 105 registry identities remain `draft` / `not_assessed`.

## Review queue

Use `profile-owner-review-queue.csv` as the canonical worklist. Current static flags:

| Priority | Count | Rule | Required action |
|---|---:|---|---|
| P0 | 85 | Auto-normalized description and no mandatory constraints | Profile owner must rewrite/confirm intent and define mandatory constraints before semantic approval. |
| P1 | 17 | Empty mandatory constraints or composition effects | Complete constraints and/or specify exact composition behavior. |
| P2 | 8 | No explicit compatibility declarations | Decide whether the Profile is composable, incompatible with named Profiles, or intentionally unresolved. |

Across all 110 local files: 85 have auto-normalized descriptions, 85 have no mandatory constraints, 102 have no composition effects, and 104 have no explicit compatible/incompatible declarations. These are review flags, not automatic defects in every domain; the owner must justify intentional emptiness.

## Required owner review

For each canonical `profile_id@profile_version`:

1. Confirm the profile's purpose, applicability, exclusions and owning skill.
2. Replace conversion/normalization descriptions with a domain-specific statement.
3. Define mandatory constraints as testable obligations, or explicitly justify an empty list.
4. Define `add` / `restrict` composition effects where the profile changes another skill rule; never allow a Profile to weaken security, privacy, audit, or project constraints.
5. Review compatibility in both directions for same-dimension profiles. Every pair must be mutually declared compatible, explicitly incompatible, or left unresolved (unresolved blocks composition).
6. Add at least one positive and one negative scenario, including conflict behavior and the fail-closed result.
7. Attach authoritative source references and limitations. Do not mark a synthetic test as independent expert review.
8. Obtain a reviewer who did not author the Profile. A `supported` outcome requires `review_outcome=ACCEPT`, evidence references, owner attestation and an independently reviewed execution record.

Use `templates/profile-owner-review.template.json` and validate completed records against `profile-owner-review.schema.json`. Do not bulk-fill domain semantics from neighboring Profiles. No script may promote lifecycle or support status automatically.

## Version and publication

Profile content is independently versioned from its skill package. Draft-only corrections made before publication may use a patch increment when they clarify the same intended scope; a scope/compatibility change affecting consumers requires a major-version decision. Update both local declaration and shared registry, preserve source paths/owner aggregation, run `validation/profile_qualification.py`, and record the change in the owning skill changelog.
