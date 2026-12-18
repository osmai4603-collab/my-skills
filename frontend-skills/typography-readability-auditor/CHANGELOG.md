# Changelog

## 2.0.0 — 2026-12-18

### Added

- Separate normative WCAG criteria from design heuristics and project-specific recommendations.
- Independent procedures for WCAG 2.2 SC 1.4.4 Resize Text, SC 1.4.10 Reflow, and SC 1.4.12 Text Spacing.
- Explicit web, Android, and iOS text-scaling guidance.
- Arabic shaping, diacritics, mixed RTL/LTR, bidi isolation, punctuation, and numeric-content test guidance.
- Evidence/confidence model, reproducible finding schema, severity/priority model, coverage and test matrices.
- Acceptance scenarios for validating the skill's own consistency and false-positive behavior.

### Corrected

- Removed the blanket rule that all positive `letter-spacing` on Arabic is prohibited.
- Removed universal minimum font-size thresholds as automatic failures.
- Clarified that line length and `ch` are guidance/measurement aids, not compliance thresholds or literal character counts.
- Clarified that source inspection alone does not prove rendered failure or WCAG failure.
- Added script-sensitive applicability handling for text-spacing overrides.

### Preserved

- Independent typography/readability audit role.
- Evidence-based inspection of source values and rendered UI.
- Arabic/RTL and numeric data as core audit concerns.
- No automatic source-code modification without user authorization.
