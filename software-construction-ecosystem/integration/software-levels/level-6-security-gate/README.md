    # Level 6 Security Gate (QG-6)

    Independent audit skill for **QG-6 — Security Gate** in the `software-levels` system.

    ## What this skill audits

    Verify security controls are applied across code, dependencies, runtime behavior, and supply chain with evidence and risk-based waivers.

    ## Gate criteria

    - **MUST:** `SC-01`, `SC-02`, `SC-03`
    - **SHOULD:** `SC-04`, `SC-05`, `SC-06`

    ## Timing

    Continuously in CI/CD and before any production release (DevSecOps / Release Gate)

    ## Required inputs

    - Secret scan/SAST/SCA/DAST reports

- ASVS target level and checklist
- SBOM/provenance artifacts
- Threat models and mitigation tracker
- Vulnerability waiver/exception register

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
