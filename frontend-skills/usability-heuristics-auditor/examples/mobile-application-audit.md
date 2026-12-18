# Example — Mobile Application Audit (Illustrative)

> مثال افتراضي للتوضيح، وليس نتيجة تدقيق لمنتج حقيقي.

## Source Profile

- Source: Running mobile application.
- Role: Standard user.
- Platform: One tested mobile OS and one device class.
- Limitation: Other OS versions, accessibility services and tablet layouts not tested.

## Unit

- `UNIT-006` — Profile Edit × Standard User × Mobile.

## Finding

- ID: `UHA-002`
- Heuristic: H3 — User Control and Freedom.
- Observation: Leaving the edit screen after changing a field silently discards changes.
- Evidence: `E3`, screen recording and repeatable steps.
- Confidence: Confirmed / Interactive.
- Severity: Medium — data entry is lost but the task can be repeated.
- Priority: P1 if the form is frequently used or changes are costly; otherwise P2 after confirming usage context. The chosen priority must state its rationale.
- Recommendation: Warn about unsaved changes and provide Stay / Discard actions with unambiguous labels.
- Acceptance: Back navigation with edits prompts a choice; Stay preserves values; Discard exits; no prompt appears when there are no unsaved changes.
