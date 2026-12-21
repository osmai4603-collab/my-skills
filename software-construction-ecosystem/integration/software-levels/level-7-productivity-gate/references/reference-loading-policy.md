# Reference Loading Policy — Level 7 Productivity & Delivery Gate

## Purpose

Minimize context load while preserving audit rigor. Load only what the current scope requires.

## Always load (full audit)

1. `../SHARED_CONTRACTS.md` (verdict, evidence, boundary rules)
2. `references/criteria-catalog.md` (gate criteria)
3. `references/maturity-rubric.md` (0-3 scoring)
4. `templates/gate-report-template.md` (output contract)

## Load on demand

- `references/official-sources.md` — when citing/justifying a normative source or resolving ambiguity.
- `templates/scorecard-snippet.md` — when producing the final merged scorecard row.
- Specific project artifacts (SRS, ADRs, CI logs, IaC, dashboards) — only those relevant to scoped criteria.

## Focused review

For a focused review (subset of criteria), load only the relevant criterion rows and evidence sources. State explicitly which criteria were **Not Assessed** and why. Do not claim a full QG-7 PASS.

## Context hygiene

- Do not load other gates' criteria catalogs unless a boundary referral requires checking ownership.
- Do not copy large external docs into the report; reference them by path/ID.
- Prefer summaries with evidence pointers (file path, section, command output, ticket ID).

## Missing references

If a required reference file is missing or unreadable, record `Blocked` for affected criteria and report the missing path.

## SKL-STD-001 alignment

- `SKILL.md` is the entry point and MUST be read first (identity, scope, profiles, workflow, verdict rules).
- `criteria-catalog.md` is the rules/criteria source of truth; do not invent criteria.
- `official-sources.md` is loaded when citing/justifying normative references.
- `maturity-rubric.md` is loaded before assigning maturity.
- Templates are loaded at reporting time to preserve the canonical contract and scorecard format.
- Missing required reference => affected criteria become `Blocked`/`Needs Verification` (never PASS by assumption).
