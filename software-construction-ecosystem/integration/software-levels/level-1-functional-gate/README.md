    # Level 1 Functional Gate (QG-1)

    Independent audit skill for **QG-1 — Functional Gate** in the `software-levels` system.

    ## What this skill audits

    Determine whether functional scope, requirements, acceptance criteria, and edge cases are complete, unambiguous, verifiable, and ready for architecture/implementation.

    ## Gate criteria

    - **MUST:** `FN-01`, `FN-02`, `FN-03`, `FN-06`
    - **SHOULD:** `FN-04`, `FN-05`

    ## Timing

    Pre-Design / Sprint Ready (before detailed architecture or implementation)

    ## Required inputs

    - SRS / PRD / backlog / user stories

- Acceptance criteria / BDD scenarios
- Domain glossary / bounded-context map (if any)
- RTM or issue tracker links
- Known business rules / exception tables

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
