# PE-22

- Role: planner-agent
- Scenario: Reject dependent tasks in the same parallel wave
- Result: PASS
- Detail: Validator rc=1; same-wave prerequisite ordering rejected. ERROR: schedule order violation: P1-02 is scheduled no later than prerequisite P1-01
- Repository: `repos/planner-agent/PE-22`
- Evidence: execution-plan.json
