# PE-39

- Role: planner-agent
- Scenario: Reject unsafe evidence path outside evidence root
- Result: PASS
- Detail: Validator rc=1; unsafe locator refused. ERROR: JSON Schema violation at evidence_registry.0.locator: '../outside.md' does not match '^(?!/)(?![A-Za-z]:)(?!.*\\\\)(?!.*(^|/)\\.\\.(/|$)).+'
- Repository: `repos/planner-agent/PE-39`
- Evidence: execution-plan.json
