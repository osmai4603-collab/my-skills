    # Level 5 Operational Gate (QG-5)

    Independent audit skill for **QG-5 — Operational Gate** in the `software-levels` system.

    ## What this skill audits

    Verify the service can be operated safely in production with SLOs, observability, actionable alerting, rollback, and incident learning.

    ## Gate criteria

    - **MUST:** `OP-01`, `OP-02`, `OP-03`, `OP-04`
    - **SHOULD:** `OP-05`, `OP-06`

    ## Timing

    Before first production launch (PRR) and continuously in operations

    ## Required inputs

    - SLO/SLI docs and dashboards

- Alert rules and paging config
- Telemetry/log/trace config
- Rollback/feature-flag procedures and test evidence
- Incident/postmortem records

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
