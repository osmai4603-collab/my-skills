# Commercial Operations — Functional Review Prompts

> Example extension version: 0.1.0  
> Status: Illustrative only; not a commercial policy specification.

## Scope

This example helps review sales, ordering, fulfillment, returns, and customer-account workflows. It does not prescribe
pricing, tax, credit, inventory, consumer-protection, or revenue-recognition policies.

## Capability discovery prompts

- Which channels can originate a quote, order, contract, or return?
- Which actor owns each stage, and which roles may approve, amend, reject, or cancel it?
- Are quotations, orders, shipments, invoices, receipts, and returns separate business records or states of one record?
- Which capabilities are in scope: catalog, pricing, availability, order capture, fulfillment, billing, payment,
  returns, refunds, customer service, or reporting?
- Which manual processes remain outside the system?

## Workflow and lifecycle prompts

For each applicable workflow, identify submission, validation, confirmation, allocation, fulfillment, partial
fulfillment, completion, cancellation, return, refund, dispute, and closure paths. Confirm which states and transitions
are actually valid for the project.

## Policy-dependent questions

| Topic | Questions; do not assume the answer |
| --- | --- |
| Pricing | Which price list, customer agreement, promotion, currency, and effective date determine the price? Can prices be overridden, and by whom? |
| Discounts | Are discounts stackable? What approvals or limits apply? Which source authorizes them? |
| Availability | Is availability based on on-hand stock, reservations, incoming supply, or another project-defined measure? |
| Order changes | At what lifecycle points can an order be amended, split, or cancelled? What downstream records must be adjusted? |
| Returns | Which return reasons, eligibility windows, inspection outcomes, and disposition choices are supported? |
| Payments and refunds | Which payment states and reconciliation source are authoritative? How are partial or duplicate outcomes handled? |
| Taxes and fees | Which jurisdictional rules and approved configuration define calculation and presentation? |

## Integration and output prompts

Trace customer, product, price, inventory, shipping, payment, tax, invoicing, and analytics data where applicable. Check
identifier mapping, duplicate messages, out-of-order updates, rejection handling, status reconciliation, and manual
recovery ownership.

## Candidate scenarios

- An order contains multiple items with different availability outcomes.
- A customer changes an order after a downstream process has begun.
- A repeated submission or callback arrives.
- A price or promotion changes between quote and confirmation.
- A partial shipment, partial return, or partial refund is requested.
- A connected service rejects or times out during a transition.

These are prompts only. Mark a scenario not applicable when project scope and evidence justify that decision.
