# PE-42

- Role: planner-agent
- Scenario: Reject risk record with understated score and level
- Result: PASS
- Detail: Validator rc=1; risk recalculation rejected understatement. ERROR: risk RISK-001 weighted_score does not match calibrated score 3.60
- Repository: `repos/planner-agent/PE-42`
- Evidence: execution-plan.json
