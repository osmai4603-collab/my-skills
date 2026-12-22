# False Positive / False Negative Guards

## False Positives to avoid

- Flagging disabled/inactive components as 1.4.11 failures.
- Flagging decorative icons/logotypes.
- Claiming 1.4.3 failure without knowing text is large/bold (threshold misapplied).
- Reporting ratio from uncomposited alpha color.
- Reporting WCAG failure from APCA advisory value.

## False Negatives to avoid

- Ignoring hover/focus/selected/error states.
- Ignoring placeholder/helper text and dark-mode pairs.
- Treating screenshot-only guess as pass when numeric ratio required.
- Ignoring non-text required boundaries/icons (1.4.11).
- Missing color-only meaning (1.4.1) because contrast passes.
