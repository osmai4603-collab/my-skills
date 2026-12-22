# Orchestrator Runtime Changelog

## [0.1.2] — 2026-12-22

- Parse the Bearer authentication scheme case-insensitively while requiring exactly two header fields and retaining constant-time token comparison.
- Reject malformed JSON and unknown fields in cancellation requests with HTTP 400; do not execute cancellation after a decoding error.
- Add API tests for malformed/unknown cancellation payloads, trailing JSON values, oversized request bodies and Bearer parsing.
- Add fixture-only three-stage dependency/handoff coverage and downstream blocking after a non-retryable prerequisite failure.

This patch improves API request integrity and test coverage. It does not add RBAC, named identities, tenant isolation, independent security approval or production readiness.

## [0.1.1] — 2026-12-22

- Changed the default listen address from all interfaces to `127.0.0.1:8090`.
- Added explicit `ORCH_ALLOW_NON_LOOPBACK_BIND=true` opt-in for controlled non-loopback binding.
- Validate `ORCH_LISTEN_ADDR` host/port and loopback policy during startup.
- Reject invalid, zero, negative and out-of-range `ORCH_POLL_MILLIS` values before creating tickers.
- Reject non-integer or out-of-range `ORCH_WORKERS` configuration.
- Added configuration boundary tests for defaults, limits, malformed values and explicit bind opt-in.

This patch hardens local preview defaults; it does not add TLS, RBAC, tenant isolation or production approval.
