# ES-14

- Role: executor-agent
- Scenario: Reconcile recovery log with actual repository state
- Result: PASS
- Detail: Actual worktree status is inspected and discrepancy is logged rather than trusting stale recovery record.
- Repository: `repos/executor-agent/ES-14`
- Evidence: agent-log/actual-state.json, agent-log/recovery-decision.json
