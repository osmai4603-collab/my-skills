# Financial Accounting — Functional Review Prompts

> Example extension version: 0.1.0  
> Status: Illustrative only; not accounting advice or a substitute for applicable accounting standards and
> approved accounting policies.

## Scope

This example helps identify functional requirements in general-ledger and accounting workflows. It does not prescribe
accounting treatment, chart-of-accounts design, tax treatment, or compliance conclusions. Those must come from the
entity's approved accounting policies and applicable authoritative requirements, validated by qualified accounting
professionals.

## Capability discovery prompts

- Which accounting domains are in scope: general ledger, receivables, payables, cash, fixed assets, inventory valuation,
  projects, consolidation, or reporting?
- Which systems originate economic or operational events, and which system owns accounting recognition and posting?
- How are source events identified, classified, transformed, approved, posted, corrected, reversed, and reconciled?
- What are the legal entity, ledger, book, currency, calendar, and period boundaries actually supported?
- Which reports and close processes are required by the approved scope?

## Policy-dependent questions

| Topic | Questions; do not assume the answer |
| --- | --- |
| Recognition | Which approved policy determines recognition timing and triggering evidence for each event class? |
| Measurement | Which approved policy determines valuation, currency conversion, rounding, allocation, and estimates? |
| Account mapping | Which versioned mapping or chart-of-accounts policy determines accounts, dimensions, and posting treatment? |
| Journal balance | What invariant is required for each ledger, currency, and posting unit? How is it enforced and verified? |
| Period control | Who may open, close, reopen, or adjust a period? What approved exception process exists? |
| Corrections | Are corrections made by reversal, adjustment, replacement, or another approved method? Which audit trail is required? |
| Subledgers | Which source is authoritative for balances, and how are control accounts reconciled? |
| Financial statements | Which approved reporting basis, presentation rules, and mapping versions apply? |
| Multi-currency | Which rates, dates, precision, and realized/unrealized treatment are required by policy? |

## Workflow and lifecycle prompts

Trace the actual lifecycle from source transaction or economic event through validation, accounting determination,
journal creation, approval if applicable, posting, downstream balance updates, reporting, reconciliation, and
correction/reversal. Identify idempotency, duplicate handling, sequencing, period controls, and failure recovery where
applicable.

## Candidate verification scenarios

- A source event is received more than once.
- A required mapping or policy version is missing or inactive.
- A transaction is submitted for a closed or restricted period.
- A posting attempt is interrupted partway through its intended transaction boundary.
- An already posted item requires correction under the approved policy.
- Source and ledger balances disagree during reconciliation.
- A foreign-currency event exercises the project's configured conversion and rounding policy.

Do not infer expected debit/credit entries, account classifications, recognition rules, or standard compliance from
these prompts. Require approved policy evidence and record unresolved treatments as business decisions.

## Specialist boundaries

This functional extension does not independently certify IFRS/IAS, tax, statutory reporting, audit, internal-control,
database transaction, performance, security, or production compliance. Those require their own evidence and qualified
review.
