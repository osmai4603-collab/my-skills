# Disaster Recovery and Retention

**Status:** Implemented controls for a single-process runtime; independent security review pending.

## Durable state

- The Runtime stores run snapshots and events in an append-only, fsync-backed JSONL journal.
- The journal rejects non-increasing sequences and repairs only incomplete trailing records.
- Process restart requeues in-flight steps for retry with adapter idempotency required.
- State is protected by a runtime lock and 0600/0700 file permissions where supported.

## Backup and restore

- Back up the journal directory atomically at the storage volume level.
- Restore only into an isolated instance that does not share the runtime lock.
- Reopen the journal and run `recover` before starting workers.
- Record restored sequence range and run count before accepting traffic.

## Retention

- Retain completed and failed run records for the project-defined period.
- Redact sensitive payload fields before export; do not log payload bodies in application traces.
- Define tenant separation before distributed or multi-project deployment.

## Recovery targets

- RPO: no acknowledged event before its durable fsync.
- RTO: bounded by journal restore and process restart; no distributed RTO is claimed in v0.1.

## Residual limitations

- v0.1 is single-node/single-process and does not provide leader election or cross-node journal replication.
- Backup scheduling and alerting are deployment responsibilities, not embedded product behavior.
