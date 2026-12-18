# Example — Prototype Audit (Illustrative)

> مثال افتراضي للتوضيح، وليس نتيجة تدقيق لمنتج حقيقي.

## Source Profile

- Source: Figma prototype and static frames.
- Platform: Responsive web design concept.
- Limitation: No implemented API, keyboard, assistive technology or production behavior.

## Unit

- `UNIT-002` — Search Results × Guest × Prototype.

## Observation

- The prototype shows a No Results screen but provides no visible way to clear or edit the active filters.
- Evidence: `E2`, named Frame and prototype path.
- Heuristic: H3 (control) and potentially H9 (recovery) depending on intended interaction.
- Confidence: Confirmed only that the supplied prototype frame lacks a visible control; not confirmed that the final product lacks one.
- Status: Record as a prototype finding or `Needs Verification` for implementation, with the limitation stated.
- Acceptance: The prototype provides an obvious way to revise/clear filters and returns users to results after changes.
