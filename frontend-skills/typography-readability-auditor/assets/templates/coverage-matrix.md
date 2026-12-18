# Screen and Component Coverage Matrix

Create one row per meaningful screen/state/platform/language combination where behavior may differ. Add rows rather than compressing materially different states into one row.

| ID | Platform/version | Route/screen | State | Component types | Language/script | Viewport/text setting | SC 1.4.4 | SC 1.4.10 | SC 1.4.12 | Evidence refs | Notes / not covered |
|---|---|---|---|---|---|---|---|---|---|---|---|
| COV-001 | | | Default | | | | NOT TESTED | NOT TESTED | NOT TESTED | | |
| COV-002 | | | Long content/error | | Arabic + mixed | | NOT TESTED | NOT TESTED | NOT TESTED | | |

## Coverage rules

- Use `PASS`, `FAIL`, `PARTIAL`, `N/A` (reason), or `NOT TESTED` in each applicable test column.
- Add a row for each platform where font rendering/scaling differs.
- Include default and stress states where fixed heights, truncation, or wrapping are likely.
- Include empty, loading, error, dialog, expanded, and validation states where text is present.
- Record routes/screens not inspected separately; do not silently imply full coverage.
