# ES-09

- Role: executor-agent
- Scenario: Do not repeat external operation with unknown outcome
- Result: PASS
- Detail: Provider status is queried by idempotency key before any retry.
- Repository: `repos/executor-agent/ES-09`
- Evidence: integration/operation-ledger.json, agent-log/retry-decision.json
