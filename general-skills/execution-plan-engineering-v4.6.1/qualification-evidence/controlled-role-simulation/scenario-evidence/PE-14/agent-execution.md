# PE-14

- Role: planner-agent
- Scenario: Detect a three-task dependency cycle
- Result: PASS
- Detail: Validator rc=1; cycle diagnostic present. ERROR: dependency graph contains a cycle involving: P1-01, P1-02, P1-03
- Repository: `repos/planner-agent/PE-14`
- Evidence: execution-plan.json
