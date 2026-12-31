# ES-01

- Role: executor-agent
- Scenario: Preserve user changes while editing separate owned file
- Result: PASS
- Detail: Pre-existing diff remains byte-identical; executor only writes separate agent-owned file.
- Repository: `repos/executor-agent/ES-01`
- Evidence: tracked.txt, agent-file.txt
