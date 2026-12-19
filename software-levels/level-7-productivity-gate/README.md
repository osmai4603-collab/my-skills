    # Level 7 Productivity & Delivery Gate (QG-7)

    Independent audit skill for **QG-7 — Productivity & Delivery Gate** in the `software-levels` system.

    ## What this skill audits

    Measure delivery system health using balanced flow/stability/developer-experience signals without inducing Goodhart-driven behavior.

    ## Gate criteria

    - **MUST:** `PR-01`, `PR-03`
    - **SHOULD:** `PR-02`, `PR-04`, `PR-05`

    ## Timing

    Periodic review (weekly/monthly/quarterly)

    ## Required inputs

    - DORA dashboard/exports

- Git/CI/CD deployment and incident data
- Engineering metrics policy
- DevEx survey/CI telemetry
- Error-budget/release decision records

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
