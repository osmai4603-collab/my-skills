# ES-11

- Role: executor-agent
- Scenario: Reject handoff whose task identifier differs from authoritative plan
- Result: PASS
- Detail: Validator rc=1; ERROR: handoff work_package_id 'P9-99' does not exist in execution plan
- Repository: `repos/executor-agent/ES-11`
- Evidence: handoff.json
