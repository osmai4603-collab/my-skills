# PE-16

- Role: planner-agent
- Scenario: Reject parallel wave lacking complete conflict review
- Result: PASS
- Detail: Validator rc=1; incomplete parallel assessment refused. ERROR: parallel wave WAVE-001 requires parallel_assessment.status='REVIEWED'
- Repository: `repos/planner-agent/PE-16`
- Evidence: execution-plan.json
