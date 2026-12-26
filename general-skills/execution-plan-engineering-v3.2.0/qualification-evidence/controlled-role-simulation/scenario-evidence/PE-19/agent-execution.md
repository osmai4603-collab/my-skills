# PE-19

- Role: planner-agent
- Scenario: Reject dependent task scheduled before its prerequisite
- Result: PASS
- Detail: Validator rc=1; schedule order violation raised. ERROR: schedule order violation: P1-02 is scheduled no later than prerequisite P1-01
- Repository: `repos/planner-agent/PE-19`
- Evidence: execution-plan.json
