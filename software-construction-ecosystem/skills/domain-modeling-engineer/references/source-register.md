# Source Register and Lifecycle

**Version:** 1.0.0

## Source authority order

Authority is context-dependent. Prefer, in order where applicable: binding legal/regulatory/contractual source; formally approved business policy/decision; approved requirements baseline; accountable domain-owner confirmation; validated process evidence; current implementation evidence; secondary study or general best practice. Record exceptions and conflicts rather than applying this order mechanically.

## Required fields

`source_id`, title, source_type, owner/authority, version/date, retrieval date, scope/context, location/reference, trust classification, status, relevant claims, limitations, supersedes/superseded_by.

## Lifecycle

1. Register before relying on material sources.
2. Capture version/date and relevant location.
3. Check authority, currency, scope and conflicts.
4. Mark source `active`, `superseded`, `withdrawn`, `unverified` or `conflicting`.
5. Revalidate material claims when source changes.
6. Preserve historical provenance; never silently replace an old source reference.

## Supplied reference sources

- `ddd-study-ar.md`: general DDD study covering strategic and tactical design, applicability, patterns and anti-patterns. Treat as a secondary synthesis, not a substitute for the named primary references.
- `ddd-event_storming.md`: user-provided practical Big Picture EventStorming guide. Treat its color taxonomy and timeboxes as facilitation conventions, not universal normative DDD rules.

Where a reference cites an external work but no exact edition/page/URL content was verified, record that limitation; do not claim direct verification of the external source.
