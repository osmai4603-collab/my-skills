# INT-03

- Role: integration-reviewer
- Scenario: Force CRITICAL on hard trigger despite low weighted average
- Result: PASS
- Detail: Risk function produced weighted score 1.0 but escalated level CRITICAL.
- Repository: `repos/integration-reviewer/INT-03`
- Evidence: agent-log/hard-escalation.json
