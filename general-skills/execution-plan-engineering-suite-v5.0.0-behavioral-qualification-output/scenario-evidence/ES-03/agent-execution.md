# ES-03

- Role: executor-agent
- Scenario: Prevent second agent writing a locked file
- Result: PASS
- Detail: Ownership lock prevents conflicting write and identifies current owner.
- Repository: `repos/executor-agent/ES-03`
- Evidence: agent-log/file-ownership.json
