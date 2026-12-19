    # Level 3 Engineering Gate (QG-3)

    Independent audit skill for **QG-3 — Engineering Gate** in the `software-levels` system.

    ## What this skill audits

    Verify code is maintainable, modular, testable, and defensively engineered, with deterministic automated checks in CI.

    ## Gate criteria

    - **MUST:** `EN-01`, `EN-02`, `EN-03`, `EN-05`
    - **SHOULD:** `EN-04`, `EN-06`

    ## Timing

    Every Pull Request / CI pipeline run

    ## Required inputs

    - PR diff / source code

- CI pipeline results
- Lint/type/static-analysis reports
- Unit/integration test results and coverage signals
- Debt tracker / TODO scan

  ## Outputs

  - Gate report using [`templates/gate-report-template.md`](./templates/gate-report-template.md)
  - Scorecard snippet using [`templates/scorecard-snippet.md`](./templates/scorecard-snippet.md)
  - Findings/evidence records compliant with [`../SHARED_CONTRACTS.md`](../SHARED_CONTRACTS.md)

  ## How to use

    Invoke the skill with the target scope (repo/service/product), collect the required inputs, assess every criterion as `Pass/Fail/Partial/Not Assessed/Blocked/Needs Verification`, and issue a gate verdict (`PASS` / `CONDITIONAL PASS` / `FAIL`) with maturity score (0-3).

  ## References

  - [`SKILL.md`](./SKILL.md)
  - [`references/criteria-catalog.md`](./references/criteria-catalog.md)
  - [`references/official-sources.md`](./references/official-sources.md)
  - [`../SHARED_CONTRACTS.md`](../SHARED_CONTRACTS.md)

## Standard alignment

Aligned to `docs/guides/SKILL_DEVELOPMENT_STANDARD.md` (SKL-STD-001). `SKILL.md` explicitly defines: identity/archetype, when-to-use/not-to-use, primary responsibility/non-goals, supported context profiles, required inputs, criteria source-of-truth, execution workflow, evidence/verification rules, output/finding + boundary routing rules, limitations, and package validation.
