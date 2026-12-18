# Example — Web Application Audit (Illustrative)

> مثال افتراضي للتوضيح، وليس نتيجة تدقيق لمنتج حقيقي.

## Source Profile

- Source: Running web application + source code.
- Role: Sales Operator.
- Platform: Desktop browser, one tested viewport.
- Limitation: No mobile or screen-reader testing.

## Unit

- `UNIT-014` — Invoice Create screen × Sales Operator × Web Desktop.
- Journey: `JRN-003` — Create and save invoice.

## Finding

- ID: `UHA-001`
- Heuristic: H9 — Error Recovery.
- Observation: After a simulated save failure, the entered line items are cleared and the user returns to the list.
- Evidence: `E3`, tested build `0.8.4`, reproduction steps recorded.
- Confidence: Confirmed / Interactive.
- Severity: High — a central task requires re-entry of meaningful data.
- Priority: P1 — a critical task is impaired; a workaround exists only by recreating the invoice.
- Recommendation: Preserve the draft and show a contextual error with a safe retry.
- Acceptance: On the same failure scenario, all previously entered values remain; the user can retry or leave without unintended submission; successful retry creates one record only.

## Coverage statement

This example assesses one unit only. It cannot support a whole-product readiness claim.
