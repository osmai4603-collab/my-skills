    # Level 2 Architectural Gate (QG-2)

    Independent audit skill for **QG-2 — Architectural Gate** in the `software-levels` system.

    ## What this skill audits

    Verify architecture is documented, decisioned, measurable by quality-attribute scenarios, and bounded to avoid distributed-monolith coupling.

    ## Gate criteria

    - **MUST:** `AR-01`, `AR-02`, `AR-03`, `AR-04`
    - **SHOULD:** `AR-05`, `AR-06`

    ## Timing

    Before structural implementation or when adding a new component/service (Architecture Review)

    ## Required inputs

    - Architecture diagrams (C4/UML/arc42)

- ADR repository
- Quality attribute scenarios / NFRs
- Service/data ownership map
- Integration contracts / API specs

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
