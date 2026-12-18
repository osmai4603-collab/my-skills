# Evidence and Finding Model

## 1. Evidence classes

| Code | Evidence type | What it establishes | Limitations |
|---|---|---|---|
| E1 | Source inspection | Declared rule, token, component constraint, or likely implementation cause | Does not alone prove rendered failure |
| E2 | Runtime/computed inspection | Final style, DOM/native properties, loaded font, dimensions, overflow metrics | May not explain user-visible impact without visual/interaction evidence |
| E3 | Screenshot/video | What is visibly rendered in a specific state and environment | Does not prove unshown states or behavior under other settings |
| E4 | Reproduced interaction/override | Failure or behavior occurs through documented steps | Must record environment and steps; one environment is not universal |
| E5 | Tool/test output | Automated or platform test result and logs | Must identify test, version, scope, and false-positive limitations |

An issue can cite multiple evidence classes. Keep evidence artifacts addressable (file path, screenshot name, test ID, log line, or URL).

## 2. Confidence status

- **CONFIRMED:** User-visible behavior has been reproduced in the relevant target environment and evidence demonstrates the reported impact.
- **SOURCE-SUPPORTED:** A source-level implementation pattern supports a plausible causal risk, but user-visible failure has not been reproduced.
- **INDICATIVE:** A screenshot, isolated value, or partial sample suggests a concern but is insufficient to establish its cause or scope.
- **UNVERIFIED:** Evidence is missing, access is unavailable, or the relevant condition could not be tested.

Do not use `CONFIRMED` for a WCAG failure unless the criterion's outcome was evaluated and evidence shows it is not met.

## 3. Result states

- `PASS`: The defined test ran and met its expected outcome for the recorded scope.
- `FAIL`: The defined test ran and did not meet its expected outcome.
- `PARTIAL`: Some tested aspects passed and others failed, or coverage is intentionally incomplete.
- `N/A`: The criterion/test does not apply; provide a reason.
- `NOT TESTED`: The test was not run.

`UNVERIFIED` is an evidence confidence label, not a substitute for a test result. Do not count `N/A` or `NOT TESTED` as passes.

## 4. Finding record — required fields

Each finding must include:

1. ID (`TRA-001`...)
2. Title and category (font loading, hierarchy, measure, resize, reflow, text spacing, Arabic shaping, mixed direction, platform scaling, numeric alignment)
3. Type: `CONFIRMED_FAILURE`, `SOURCE_RISK`, `HEURISTIC_IMPROVEMENT`, or `DEPENDENCY`
4. Criterion/policy: WCAG SC and level if applicable, platform guidance, project policy, or heuristic
5. Severity, priority, confidence
6. Route/screen, state, component, language/script
7. Environment: browser/OS/device, viewport/scale, locale, font
8. Evidence references and reproduction steps
9. Expected versus observed behavior
10. User impact and affected workflow
11. Specific remediation (not a broad instruction like “improve typography”)
12. Retest steps and acceptance condition

## 5. Evidence discipline

- Use source path + line or component identifier for E1.
- Use computed property/value, font-load status, and bounding/overflow measurements for E2 when available.
- Use a screenshot/video with a stable label and environment metadata for E3.
- Write numbered steps, inputs, settings, and expected/actual outcomes for E4.
- Name the tool/version, test case, output, and scope for E5.
- Redact real names, account numbers, personal data, and secrets from evidence.
- If a finding cannot be reproduced, downgrade confidence and state what remains uncertain; do not silently keep a confirmed label.

## 6. WCAG mapping discipline

A CSS property is not itself a WCAG failure. A source pattern may be a risk indicator. Map a finding to a WCAG criterion only when:

- The content and technology fall within the criterion's scope;
- The relevant test condition was applied;
- The criterion's success/failure outcome was evaluated; and
- Evidence demonstrates the content or functionality outcome.

If the audit did not run the relevant test, report the implementation concern without claiming a criterion failure.
