# Source Register — Data Architecture Engineer

Accessed/reviewed: `2026-12-20`. Official sources are guidance/input references; their authority and applicability must be decided per project. Pin version-specific documentation to the deployed/target technology version rather than assuming `/current` matches it.

## SRC-DA-001 — PostgreSQL 19 — Schemas

- URL: <https://www.postgresql.org/docs/19/ddl-schemas.html>
- Purpose: Official PostgreSQL documentation; schema namespaces and object organization. PostgreSQL 19 release was announced 2026-11-19; the project target version must still be discovered and documentation pinned to that target.
- Status: `Registered`; confirm current revision and applicability before relying on version-sensitive behavior.
- Owner: skill maintainer / domain reviewer

## SRC-DA-002 — PostgreSQL 19 — Constraints

- URL: <https://www.postgresql.org/docs/19/ddl-constraints.html>
- Purpose: Official documentation for primary/foreign keys, unique and check constraints.
- Status: `Registered`; confirm current revision and applicability before relying on version-sensitive behavior.
- Owner: skill maintainer / domain reviewer

## SRC-DA-003 — PostgreSQL 19 — Indexes

- URL: <https://www.postgresql.org/docs/19/indexes.html>
- Purpose: Official guidance for index types and access method behavior.
- Status: `Registered`; confirm current revision and applicability before relying on version-sensitive behavior.
- Owner: skill maintainer / domain reviewer

## SRC-DA-004 — PostgreSQL 19 — MVCC Introduction

- URL: <https://www.postgresql.org/docs/19/mvcc-intro.html>
- Purpose: Official explanation of concurrency control and snapshots; use docs matching deployed major version.
- Status: `Registered`; confirm current revision and applicability before relying on version-sensitive behavior.
- Owner: skill maintainer / domain reviewer

## SRC-DA-005 — PostgreSQL 19 — Transaction Isolation

- URL: <https://www.postgresql.org/docs/19/transaction-iso.html>
- Purpose: Transaction isolation behavior and serialization failure handling.
- Status: `Registered`; confirm current revision and applicability before relying on version-sensitive behavior.
- Owner: skill maintainer / domain reviewer

## SRC-DA-006 — Go — Accessing relational databases

- URL: <https://go.dev/doc/database/>
- Purpose: Implementation handoff context for Go database access; not a design mandate.
- Status: `Registered`; confirm current revision and applicability before relying on version-sensitive behavior.
- Owner: skill maintainer / domain reviewer
