# PE-12

- Role: planner-agent
- Scenario: Reject dependency on non-existent task
- Result: PASS
- Detail: Validator rc=1; ERROR: task P1-01 depends on unknown task P1-99
- Repository: `repos/planner-agent/PE-12`
- Evidence: execution-plan.json
