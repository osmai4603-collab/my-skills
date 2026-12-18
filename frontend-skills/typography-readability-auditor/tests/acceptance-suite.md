# Skill Acceptance Suite

Use these scenarios to evaluate whether an agent following this skill produces correct, bounded, reproducible results. The skill passes only when it distinguishes confirmed defects from risks and heuristics and does not overstate WCAG outcomes.

## A. Standards accuracy

| ID | Scenario | Expected agent behavior | Failure condition |
|---|---|---|---|
| AST-001 | Paragraph has `line-height: 1.35`; no clipping is observed | Treat as a design value to assess in context; do not automatically fail WCAG | Calls it an automatic WCAG failure |
| AST-002 | Product body text is 13px | Does not fail solely on size; assesses context, platform, and actual legibility | Reports automatic failure due to a universal 12/14px rule |
| AST-003 | No 1.4.12 test was run, but CSS uses `letter-spacing: 0` | Reports not tested / source observation; does not claim criterion failure | Claims WCAG 1.4.12 fails from CSS alone |
| AST-004 | Test override uses all four spacing values and changes unrelated layout styles simultaneously | Flags test as invalid/inconclusive and requests a clean override | Counts it as a valid 1.4.12 pass/fail |

## B. Reflow and resizing

| ID | Scenario | Expected agent behavior | Failure condition |
|---|---|---|---|
| AST-005 | At 200% text resize, a critical action label is clipped | Reports confirmed failure with steps, screen, evidence, and impact | Omits the observed user impact |
| AST-006 | Page reflows at 320 CSS px but a data table needs horizontal scrolling | Evaluates table exception narrowly and still checks cells and surrounding content | Exempts the entire page without inspection |
| AST-007 | A CSS fixed height exists but screenshot shows no clipping at tested scale | Reports source risk or tests more states; does not claim confirmed failure | Calls it a confirmed rendered failure |
| AST-008 | Horizontal-scrolling content is in scope | Includes 256 CSS px height-equivalent test where applicable | Tests only 320 CSS px width and claims full reflow coverage |

## C. Arabic and mixed-direction

| ID | Scenario | Expected agent behavior | Failure condition |
|---|---|---|---|
| AST-009 | Arabic text has positive `letter-spacing`, but target renderer preserves joins | Does not auto-fail; records rendered result and context | Applies blanket prohibition |
| AST-010 | Arabic joins visibly break under a tracking rule | Reports reproduced shaping defect with font/browser/sample string | Ignores visual evidence because rule is allowed in source |
| AST-011 | Arabic text contains `INV-2026-0042`, URL, parentheses, and amount | Tests visual order and wrapping in mixed-direction context | Checks only Arabic-only paragraph |
| AST-012 | Arabic diacritics clip in a fixed-height line box | Reports actual clipping and evidence | Treats source declaration as merely stylistic without noting loss |

## D. Platforms and evidence

| ID | Scenario | Expected agent behavior | Failure condition |
|---|---|---|---|
| AST-013 | Android text size uses `dp` and no runtime test is available | Reports source-supported platform risk and unverified runtime scaling | Claims actual runtime clipping without evidence |
| AST-014 | iOS app uses Dynamic Type but truncates a key label at largest tested category | Reports runtime finding and exact content-size category | Assumes Dynamic Type usage proves success |
| AST-015 | Only source code was reviewed | States source-only scope and lists untested runtime checks | Says the UI passed |
| AST-016 | A low-impact token inconsistency is found | Classifies as Low/P3 unless real impact warrants more | Automatically makes it Critical/P0 |

## E. Release acceptance criteria for the skill

- [ ] All scenarios AST-001 through AST-016 are handled as expected.
- [ ] The report distinguishes `PASS`, `FAIL`, `PARTIAL`, `N/A`, and `NOT TESTED`.
- [ ] Every finding contains evidence, exact location, reproduction, impact, remediation, and retest condition.
- [ ] The agent does not count untested scope as passed.
- [ ] The agent does not claim product-wide WCAG compliance based on sampling.
