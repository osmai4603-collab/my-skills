# Severity and Priority Model

## 1. Severity

Assess user impact, content importance, frequency, and availability of a practical workaround.

| Severity | Definition | Typical examples |
|---|---|---|
| Critical | Core content cannot be read or an essential task cannot be completed because of a confirmed text failure; no reasonable workaround | Primary total/confirmation text is fully clipped; essential action label becomes unavailable at required text scaling |
| High | Significant readability barrier affects a major workflow or a broad set of users/components | Important form labels or errors overlap at enlarged text; Arabic shaping is broken in key financial identifiers |
| Medium | Noticeable degradation with bounded scope or a reasonable workaround | Repeated long-line density in reading content; truncation of secondary but useful metadata |
| Low | Limited inconsistency or refinement with little demonstrated user impact | Minor type-token inconsistency in a low-impact label |

Do not make a finding Critical/High solely because a font size is below a heuristic threshold. Explain the real context and observed impact.

## 2. Priority

| Priority | When to use |
|---|---|
| P0 — release blocker | Confirmed Critical issue, or confirmed failure of a required accessibility criterion affecting essential content/functionality in the release scope |
| P1 — urgent | High severity, or repeated Medium issue across important workflows/components |
| P2 — planned | Medium bounded issue or recurring consistency improvement |
| P3 — backlog | Low-severity refinement or isolated design-system cleanup |

A `SOURCE_RISK`, `INDICATIVE`, or `UNVERIFIED` item must not be represented as a confirmed release-blocking failure. It may be scheduled for validation at an appropriate priority.

## 3. Additional modifiers

Consider:

- **Reach:** number of screens, components, locales, and users affected.
- **Task criticality:** financial totals, consent, payment, error recovery, identity confirmation, and primary actions deserve greater scrutiny.
- **Frequency:** persistent, intermittent, or rare state.
- **Workaround:** whether users can access the full content through a reasonable alternative.
- **Confidence:** evidence strength limits how strongly the audit may state the issue.

## 4. Do not conflate dimensions

Severity describes user impact. Priority describes remediation urgency. Confidence describes evidence strength. WCAG level describes criterion level. These are not interchangeable.
