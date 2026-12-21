    # Level 4 Technical Gate (QG-4)

    Independent audit skill for **QG-4 — Technical Gate** in the `software-levels` system.

    ## What this skill audits

    Verify the system is reproducibly buildable, configurable, deployable, and environment-portable with infrastructure as code.

    ## Gate criteria

    - **MUST:** `TC-01`, `TC-02`, `TC-03`, `TC-04`
    - **SHOULD:** `TC-05`, `TC-06`

    ## Timing

    Before Staging/Production release (Build & Provisioning Gate)

    ## Required inputs

    - CI/CD pipeline configs

- Dockerfile/OCI image/build logs
- IaC repositories/manifests
- Environment config/secret references
- Deployment/release records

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
