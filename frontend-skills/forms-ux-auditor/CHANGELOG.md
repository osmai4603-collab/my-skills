# Changelog

## 2.0.0 — 2026-12-18

### Added

- Formal audit contract, scope profiles, terminology, and responsibility boundaries.
- Stable form inventory, lifecycle-state model, risk bands, and coverage calculations.
- Structured criteria catalog with requirement types, applicability, test methods, evidence requirements, and WCAG traceability.
- Evidence taxonomy (`SRC`, `VIS`, `INT`, `AX`, `AT`, `DOC`, `LOG`) and separate confidence model.
- Manual testing protocol for keyboard, focus, assistive technology, validation, submission, and recovery.
- Separate severity, priority, confidence, standards results, UX score, coverage, and readiness gates.
- Inventory, test matrix, finding, and final-report templates.
- Twelve reference scenarios and skill acceptance tests.

### Corrected

- Removed the incorrect implication that WCAG 3.3.2 universally requires every label to be persistently visible.
- Classified persistent visible labels, single-column layouts, validation timing, and similar patterns as UX practices/contextual heuristics unless a separate normative criterion is demonstrably failed.
- Added applicability controls for WCAG 3.3.4 and distinguished 3.3.7 from 3.3.8.
- Added rules against treating static code or screenshots as proof of runtime or assistive-technology behavior.

### Retained

- Specialist identity focused on forms and data-entry experiences.
- Original checklist topics that remain useful, remapped into the authoritative criteria catalog.
- Finding IDs, prioritized remediation, and no automatic project-file modifications.

### Release limitations

- Desk-reviewed reference scenarios; not executed against a real application or independent agent host.
- Live browser, native-device, and assistive-technology tests must be performed within each project audit before claims depending on them.
