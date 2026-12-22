# Evidence Standard

**Version:** 1.0.0

## الأدلة classes

- `E1 Authoritative`: approved policy, signed decision, authoritative requirement or domain-owner confirmation with traceable identity/date.
- `E2 Corroborated`: multiple consistent operational records, process examples or independent sources.
- `E3 Observed`: code, UI, database, logs or current process behavior; proves observed implementation/behavior, not necessarily intended business truth.
- `E4 Hypothesis`: analyst/model inference awaiting validation.
- `E5 Conflict`: sources disagree or authority is unresolved.
- `E0 Missing`: no evidence supplied.

## الحالة vocabulary

`confirmed`, `proposed`, `assumed`, `conflicting`, `unresolved`, `rejected`.

## Minimum evidence record

`evidence_id`, source_id, excerpt/location, observed claim, evidence class, date/version, scope/context, owner, limitations, linked terms/rules/decisions and validation status.

## Claim discipline

- A claim is not confirmed solely because it appears in code or a schema.
- A domain expert's statement is recorded with role and date; disputed claims remain conflicting.
- Assumptions are not silently promoted to rules.
- Confidence is qualitative and must cite its basis.
- Do not claim review or approval without recorded reviewer evidence.
