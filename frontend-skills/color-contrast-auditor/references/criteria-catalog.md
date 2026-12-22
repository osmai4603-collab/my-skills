# Color Contrast Criteria Catalog (Source of Truth)

This catalog defines auditable criteria owned by `color-contrast-auditor`. It is the source of truth for contrast-related verdicts.

## Normativity

- `NR` = Normative Requirement (WCAG 2.2 when in declared conformance scope).
- `BP` = Best Practice / advisory (APCA or UX suggestion) — never reported as WCAG failure.

## Verification states (use exactly)

`Verified` | `Partially Verified` | `Needs Verification` | `Not Assessed` | `Not Applicable` | `Blocked` | `No Finding`

## Criteria

| criterion_id | title | type | source | applies_to | verification_method | required_evidence | pass_condition | fail_condition | N/A rule | limitations |
|---|---|---|---|---|---|---|---|---|---|---|
| CTR-1.4.3-TEXT | Text contrast minimum (AA) | NR | WCAG 2.2 SC 1.4.3 (AA) | Normal/large text foreground vs background | Extract actual colors; resolve alpha compositing; compute ratio via `scripts/check_contrast.py` | element/location, fg/bg (with alpha), computed ratio, font size/weight or size category, theme/state | >=4.5:1 normal text; >=3:1 large text (per WCAG definition) | Ratio below threshold for applicable text | Inactive/disabled UI component text, pure decoration/incidental, logotypes, or text in image where criterion exception applies; document reason | Static code cannot prove rendered/runtime-computed colors in all cases (gradients, images, overlays) |
| CTR-1.4.6-TEXT-AAA | Text contrast enhanced (AAA) | NR (only if AAA requested) | WCAG 2.2 SC 1.4.6 (AAA) | Text when AAA in scope | Same as 1.4.3 | Same as 1.4.3 + declared AAA scope | >=7:1 normal; >=4.5:1 large | Below AAA threshold when AAA required | Same exceptions as 1.4.3; N/A if AAA not requested | Same as 1.4.3 |
| CTR-1.4.11-NT | Non-text contrast (AA) | NR | WCAG 2.2 SC 1.4.11 (AA) | UI component boundaries/states required to identify component, and graphical objects required to understand content | Identify required visual part/state; measure adjacent colors via script | component/state, adjacent color pair(s), ratio, why part is required | >=3:1 against adjacent colors for required parts/states | Required boundary/icon/indicator below 3:1 | Inactive components; decorative graphics; appearance determined by user agent and not modified; cases where visual presentation is essential | Focus rings/gradients/shadows may need runtime pixel/context check |
| CTR-1.4.1-USE-OF-COLOR | Use of color (A) | NR | WCAG 2.2 SC 1.4.1 (A) | Links/errors/required/status/chart series/selection conveyed by color | Inspect UI/state semantics and cues; code + screenshot/runtime as available | element/state, observed color-only cue, alternative cue presence/absence | Meaning not conveyed by color alone (text/icon/pattern/underline/shape/label present) | Color is the only means to convey meaning/state | Purely decorative color differences | Static review may miss dynamic state cues; mark Needs Verification if uncertain |
| CTR-APCA-ADVISORY | APCA perceptual contrast advisory | BP | WCAG 3.0 APCA (draft guidance, advisory only) | Text where extra readability tuning requested | Compute/report Lc only if tool/support requested; do not replace WCAG 2.2 | fg/bg, font size/weight context, Lc if computed | Meets agreed advisory target | Below advisory target (advisory only) | N/A unless advisory requested | Not a WCAG 2.2 pass/fail; never label as WCAG failure |

## Ownership / referral notes

- **Primary owner:** contrast ratio computation and pass/fail for contrast criteria; use-of-color within audited UI states.
- **Refer to typography-readability-auditor:** font size/weight choice, readability/spacing (except when reporting measured size category for threshold selection).
- **Refer to ui-design-principles-auditor:** visual hierarchy/emphasis not based on ratio.
- **Refer to design-system-tokens-auditor:** token naming/alias/theme architecture/hardcoded-token policy root cause.
- **Refer to forms-ux-auditor / usability-heuristics-auditor:** form flow/task impact beyond color cue.
