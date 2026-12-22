# UI Design Principles Auditor

مهارة تدقيق مبادئ التصميم البصري والاتساق لنظم Frontend.

## Scope

Visual hierarchy, C.R.A.P/Gestalt, consistency, affordance/signifiers, RTL/LTR visual layout signals, and visual accessibility triage (non-numeric ownership for contrast).

## Ownership

- Primary owner for visual design principle findings.
- Contrast ratio verdicts are owned by `color-contrast-auditor` (refer via contract).
- Token architecture root-cause owned by `design-system-tokens-auditor`.

## Key files

- `SKILL.md` (entrypoint)
- `references/` (criteria/checklists/modules/platform guidance)
- `scripts/` (report/bridge validators)

## Limits

No full WCAG/accessibility certification; no taste-only findings without evidence.
