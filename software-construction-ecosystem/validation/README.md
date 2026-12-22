# Validation and Reproducible Test Execution

All commands below are run from the extracted ecosystem root. The test harness uses the active Python interpreter (`sys.executable`) and has no dependency on a particular virtual-environment path or files outside this package.

## 1. Install development dependencies

```bash
python3 -m pip install -r validation/requirements-dev.txt
```

## 2. Run the unified package gate

```bash
python3 validation/test_runner.py
```

The runner executes, in order:

1. `validation/validate_ecosystem.py` — required-file inventory, Markdown links, JSON parsing, JSON Schema meta-validation, example validation, negative rejection checks, Rule ID references, Profile schema/registry validation and Gold Dataset schema validation.
2. `pytest -q validation` — positive and negative contract examples, non-vacuous example-count assertions, Profile v2 shape/uniqueness/compatibility checks, fail-closed Profile resolution, package self-containment and Gold Dataset coverage/status checks.

## 3. Run Runtime checks

```bash
(cd orchestrator-runtime && go test ./...)
(cd orchestrator-runtime && go test -race ./...)
(cd orchestrator-runtime && go vet ./...)
```

## 4. Coverage and interpretation

`validation/coverage-manifest.json` lists required suites and package-relative paths. An empty `external_inputs` list is intentional: the package validation suite must be reproducible from the archive alone.

The current Gold Dataset contains 126 synthetic scenario specifications; execution remains `NOT_RUN`, and independent skill behavior evaluation remains `NOT_ASSESSED`. A schema-valid scenario is not a successful skill evaluation. The tests here establish only structural, contract and selected resolver/runtime behavior; they do not prove expert output quality, production security, real multi-skill integration or support for every declared Profile.
