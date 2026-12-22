# Validation

## Structural + schema/profile/link validation

```bash
python3 validation/validate_ecosystem.py
```

## Contract tests (requires dev deps)

```bash
python3 -m venv /tmp/opencode/sce-venv
/tmp/opencode/sce-venv/bin/pip install -r validation/requirements-dev.txt
/tmp/opencode/sce-venv/bin/python -m pytest -q validation/test_contracts.py
```

## Unified runner (P3-03)

```bash
/tmp/opencode/sce-venv/bin/python validation/test_runner.py
```

## Notes

- Full schema validation requires `jsonschema` (system Python may not have it).
- This layer validates structure/contracts only; it does **not** provide skill behavioral assessment (P4) or integration/runtime approval (P5/P6/P7).
