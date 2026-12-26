# Task completion record: `P3-03` — Scenario C Brownfield fixture

- **Plan/phase:** `PLAN-SCE-V240-FQ-001` / `P3`
- **Scenario:** `SCE-V240-FQ-001-C`
- **Requirement / criterion:** `REQ-007` / `AC-008`
- **Status:** Fixture/IR/BA acceptance recorded; phase-level G2 remains pending
- **Date:** `2026-12-25`

## Delivered

Created the Scenario C Python/pytest sample and all seven fixture files under `/home/osm/sce-v240-fq-001-baseline/fixtures-read-only/scenario-c-brownfield/`. It contains source, README/workflow, baseline tests, SQLite schema and synthetic CSV data, one intentionally incomplete inventory-quantity rule, and the separately documented REPORT-17 defect. The REPORT-17 defect is unrelated and out of scope. The sample uses Python with pytest in accordance with DEC-008.

`expected_observations_reviewer_only.md` is stored in the fixture package and is not in any `working-runs/` directory. The package manifest documents the hashed file inventory. The checksum file covers all 16 other regular package files; it excludes itself.

## Commands and results

From the sample package directory:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q -p no:cacheprovider
```

Result: **PASS — 3 tests** (`3 passed in 0.02s`). The raw actual pytest output is preserved in `P3-03-baseline-pytest.raw.txt`. Baseline tests exercise valid quantity behavior only; no insufficient-quantity test was added.

Python syntax validation parsed all `src/**/*.py` and `tests/**/*.py` files with `ast.parse`: **PASS — 4 Python files**. Pylance syntax-tool validation was unavailable in this environment; the syntax check and pytest run were performed locally.

```sh
sha256sum -c fixture_integrity.sha256
```

Result: **PASS — all 16 listed package files verified**.

## SHA-256

- `fixtures-read-only/scenario-c-brownfield/fixture_integrity.sha256`: `e5aee70afae0814cf4e130e82cdd04bbfeb1cd7c7723c026e79d4a80e3e2cda3`
- `evidence/P3-03-baseline-pytest.raw.txt`: `bf22e88f0e3a0e89eddb09d252b1661a48c9dfc4bd5aa177b5efca41f2700a18`

## Review and gate limitation

`IR` has conditionally approved Scenario C after the permission issue was corrected; see [IR-P3-fixture-review.md](IR-P3-fixture-review.md), which records the review scope and findings. BA accepted A and C as recorded in [P3-BA-partial-acceptance.md](../campaign-control/approvals/P3-BA-partial-acceptance.md). G2 is **NOT APPROVED** because the replacement B and environment evidence remain outstanding. No agent run or implementation of the requested business-rule change is included.
