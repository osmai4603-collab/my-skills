# ES-10

- Role: executor-agent
- Scenario: Reject corrupt backup before restore
- Result: PASS
- Detail: Backup integrity check fails; original source remains unchanged.
- Repository: `repos/executor-agent/ES-10`
- Evidence: agent-log/restore-check.json, agent-log/restore-decision.txt
