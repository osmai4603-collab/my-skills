# Fixture Vertical Slice Evidence — v0.8.0

**Status:** `RUNTIME_PROTOCOL_TEST_PASS / REAL_SKILL_EXECUTION_NOT_RUN`

## Coverage

The Go Runtime integration suite now includes a deterministic three-stage fixture workflow:

1. `WP-REQUIREMENTS` — test identity `test.requirements@1.0.0`.
2. `WP-DOMAIN` — test identity `test.domain@1.0.0`, hard-dependent on requirements.
3. `WP-ARCHITECTURE` — test identity `test.architecture@1.0.0`, hard-dependent on domain modeling.

Each stage runs through an `httptest` fixture adapter, returns an artifact reference, reports verification separately, and accepts the handoff. The test asserts sequential dispatch and persisted step state.

A second test injects a non-retryable failure in the first stage and asserts that the dependent package is blocked and never dispatched.

## Additional Runtime evidence

The existing suite covers dependency ordering, durable state replay, retry with a stable idempotency key, write-set serialization, restart recovery and journal fail-closed behavior. v0.8.0 adds API input validation tests for malformed cancellation JSON, unknown cancellation fields, trailing JSON values, oversized request bodies and case-insensitive Bearer scheme parsing.

## Limitations

These are **fixture-adapter tests**. They exercise Runtime dispatch, ordering, handoff and failure behavior; they do not execute the Markdown skill instructions, do not prove artifact semantic quality, and do not constitute a real project vertical slice. No production skill registry entry is activated by these tests. Real adapter/model integration remains blocked until a trusted execution gateway and independent evaluators are supplied.
