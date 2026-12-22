# Runtime Security Review Addendum — v0.8.0

**Runtime:** `0.1.2` — Technical Preview / Not Production Approved  
**Review type:** Local implementation hardening and automated regression tests  
**Independent security signoff:** Not performed

## Changes implemented

- Authorization parsing now treats the HTTP `Bearer` scheme case-insensitively, requires exactly two header fields, and retains constant-time token comparison.
- The cancellation endpoint now rejects malformed JSON and unknown fields with HTTP 400. It no longer ignores decoding errors and proceeds with a cancellation side effect.
- Tests assert that malformed and unknown-field cancellation requests do not set `CancelRequested`.
- Request decoding is tested against trailing JSON values and payloads larger than the 8 MiB API limit.
- The existing local controls remain: loopback-only default bind, explicit non-loopback opt-in, required API token, strict JSON decoding, out-of-scope operation denial, readiness fail-closed on journal fault, bounded retry and stable idempotency key.

## Evidence

- `internal/api/server_test.go`: authentication, case-insensitive scheme, cancellation validation, trailing-value rejection, oversized payload rejection, health and readiness tests.
- `internal/config/config_test.go`: bind-address, polling interval and worker-count boundaries.
- `internal/engine/engine_test.go`: fixture three-stage workflow, dependency order, handoff persistence, failed-prerequisite downstream blocking, idempotency, write-set serialization, restart recovery and journal fault.
- `go test ./...`, `go test -race ./...` and `go vet ./...` pass in the v0.8.0 build environment.

## Production blockers remain

1. One privileged bearer token is not named identity, role-based access control, approval binding or separation of duties.
2. There is no tenant/project isolation boundary or external authorization integration.
3. TLS termination, certificate lifecycle, secret rotation and external secret storage are deployment responsibilities, not built into this preview.
4. Audit retention, tamper-evident external checkpoints, log redaction, metrics/tracing and alerting are incomplete.
5. Journal encryption, compaction, backup and restore exercises, distributed storage, leader election and multi-node recovery are absent.
6. Independent threat modeling, penetration/abuse testing and operational security signoff remain outstanding.

**Decision:** v0.8.0 is safer for bounded isolated local testing than v0.7.0, but it remains a single-process Technical Preview. Do not expose it directly to the public Internet or use it for production changes.
