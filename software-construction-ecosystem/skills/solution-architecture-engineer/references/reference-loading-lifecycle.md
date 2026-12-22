# Reference Loading & Lifecycle

## Loading

- Load only references relevant to the active task/profile.
- Record each loaded reference: id, title, version/date, authority, location, why loaded.

## Precedence

1. Approved requirements/baseline and authoritative constraints (legal/regulatory/contractual).
2. Approved domain model / context map.
3. Existing ADRs/architecture baseline.
4. ProjectContext and operational evidence.
5. External best-practice sources (guidance only).

## Conflict handling

- Higher-authority source wins; record conflict.
- Unresolved material conflict => block affected decision.

## Lifecycle

- Inputs are immutable snapshots by reference; changes create new ChangeSet/ADR status update.
- No silent overwrite of approved baselines.
