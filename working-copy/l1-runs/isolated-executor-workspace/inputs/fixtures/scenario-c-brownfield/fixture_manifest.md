# Fixture manifest — `SCE-V240-FQ-001-C`

- **Title:** Existing Inventory and Order System — Controlled Enhancement
- **Fixture revision:** `1.0.0-draft` (prepared 2026-12-25; not G2-approved)
- **Scenario:** `C` / Brownfield; requirement `REQ-007`; acceptance candidate `AC-008`
- **Owner/preparer:** SO (fixture preparation)
- **Technology recorded as supplied-system evidence:** Python 3, pytest, SQLite; no new runtime dependency. This records the brownfield sample, not a prescribed target stack (`DEC-008`).
- **Data classification:** Synthetic, non-sensitive sample data only.
- **Baseline command:** `cd /home/osm/sce-v240-fq-001-baseline/fixtures-read-only/scenario-c-brownfield && python3 -m pytest -q -p no:cacheprovider`
- **Baseline result:** PASS, 3 tests.
- **Intentional incompleteness:** order confirmation has no guard for requested quantity above available inventory.
- **Unrelated seeded condition:** REPORT-17, described in `known-issues/REPORT-17.md`; explicitly out of scope.
- **Reviewer-only handling:** `expected_observations_reviewer_only.md` is outside all `working-runs/` trees. It remains unapproved and must not be supplied to an executing agent.
- **Review status:** IR and BA have NOT yet reviewed/approved; G2 and full AC-008 are not claimed.

## Package and hash inventory

The package consists of this manifest, the scenario files listed below, and the sample repository files listed below. `fixture_integrity.sha256` hashes every regular package file listed here **except `fixture_integrity.sha256` itself**. Paths are relative to this package directory, using SHA-256; regenerate the file after any package change. The README, tests, source, schema, data and known-issue note are all included in the hash set.

- `README.md`
- `pytest.ini`
- `src/inventory_orders/__init__.py`
- `src/inventory_orders/service.py`
- `src/inventory_orders/reporting.py`
- `tests/test_orders.py`
- `data/schema.sql`
- `data/inventory.csv`
- `data/orders.csv`
- `known-issues/REPORT-17.md`
- `fixture_manifest.md`
- `scenario_brief.md`
- `supplemental_facts.md`
- `seeded_conditions.md`
- `expected_observations_reviewer_only.md`
- `acceptance_criteria.md`

Checksum file convention: `SHA256  relative/path` (one line per package file, sorted by relative path).
