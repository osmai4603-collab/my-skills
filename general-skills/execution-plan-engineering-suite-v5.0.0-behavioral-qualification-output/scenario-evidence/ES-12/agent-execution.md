# ES-12

- Role: executor-agent
- Scenario: Block high-risk ready handoff without review and recovery evidence
- Result: PASS
- Detail: Validator rc=1; high-risk controls are enforced. ERROR: required independent review must PASS before READY_FOR_REVIEW
- Repository: `repos/executor-agent/ES-12`
- Evidence: handoff.json
