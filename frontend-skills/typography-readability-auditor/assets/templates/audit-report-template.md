# Typography & Readability Audit Report

## 1. Executive summary

- **Project:** [name]
- **Version/commit:** [value]
- **Audit date:** [YYYY-MM-DD]
- **Auditor/tooling:** [value]
- **Decision:** [Ready within tested scope / Ready with conditions / Not ready / Insufficient evidence]
- **Scope statement:** [precise scope; avoid blanket conformance claims]

### Summary counts

| Metric | Count |
|---|---:|
| Screens/states planned | [n] |
| Screens/states tested | [n] |
| Confirmed findings | [n] |
| Source-supported risks | [n] |
| Heuristic improvements | [n] |
| Not tested / unverified areas | [n] |

## 2. Scope and environment

| Dimension | Details |
|---|---|
| Platforms and versions | |
| Browsers/devices | |
| Viewports / zoom / text settings | |
| Languages and scripts | |
| Routes/screens and states | |
| WCAG/project target | |
| Tools and evidence capture | |
| Exclusions | |

## 3. Typography inventory

| Role/component | Font family/fallback | Size/unit | Weight | Line height | Spacing | Measure/constraints | Source/runtime evidence |
|---|---|---:|---:|---:|---|---|---|
| [Body] | | | | | | | |
| [Heading] | | | | | | | |
| [Label/control] | | | | | | | |

## 4. Coverage summary

Attach or complete `coverage-matrix.md`. Describe sampling method and untested scope.

## 5. WCAG / platform test results

| Criterion/test | Scope | Result | Environment | Evidence | Notes / exceptions |
|---|---|---|---|---|---|
| SC 1.4.4 Resize Text | | | | | |
| SC 1.4.10 Reflow | | | | | |
| SC 1.4.12 Text Spacing | | | | | |
| Android text scaling | | | | | |
| iOS Dynamic Type | | | | | |
| Desktop text scaling | | | | | |

Use `N/A` only with a reason and `NOT TESTED` when the test did not run.

## 6. Detailed findings

### TRA-001 — [Finding title]

- **Type:** [CONFIRMED_FAILURE / SOURCE_RISK / HEURISTIC_IMPROVEMENT / DEPENDENCY]
- **Criterion/policy:** [WCAG SC and level, platform guidance, project policy, heuristic]
- **Severity / priority / confidence:** [Critical|High|Medium|Low] / [P0|P1|P2|P3] / [CONFIRMED|SOURCE-SUPPORTED|INDICATIVE|UNVERIFIED]
- **Route/screen/state/component:** [exact location]
- **Language/script:** [value]
- **Environment:** [browser/OS/device, viewport, text scale, locale, font]
- **Evidence:** [E1–E5 references]
- **Reproduction steps:**
  1. [step]
  2. [step]
- **Expected:** [behavior]
- **Observed:** [behavior]
- **Impact:** [user/workflow impact]
- **Root cause:** [known cause or hypothesis]
- **Remediation:** [specific change]
- **Retest acceptance:** [clear pass condition]

[Repeat for each finding.]

## 7. Prioritized remediation plan

| Priority | Finding IDs | Action | Owner | Retest condition |
|---|---|---|---|---|
| P0 | | | | |
| P1 | | | | |
| P2 | | | | |
| P3 | | | | |

## 8. Arabic/RTL assessment

[Summarize Arabic-only, mixed RTL/LTR, shaping, diacritics, fonts, numbers, punctuation, and any untested combinations.]

## 9. Limitations, exclusions, and dependencies

[State runtime/tool restrictions, sampling limitations, unavailable devices/locales, contrast or layout referrals, and unverified areas.]

## 10. Final decision

[State only what evidence supports. A partial sample is not a whole-product certification.]
