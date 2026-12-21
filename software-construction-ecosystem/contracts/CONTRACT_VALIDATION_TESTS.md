# Contract Validation Tests

The following examples are intended to validate against their matching schema using a JSON Schema Draft 2020-12 validator.

| Example | Schema | Expected |
|---|---|---|
| `project-context.example.json` | `project-context.schema.json` | Valid |
| `requirement.example.json` | `requirement.schema.json` | Valid (legacy v1.0.0) |
| `requirement-v2.example.json` | `requirement-v2.schema.json` | Valid (v2.0.0) |
| `requirements-baseline.example.json` | `requirements-baseline.schema.json` | Valid (v1.0.0) |
| `design-artifact.example.json` | `design-artifact.schema.json` | Valid |
| `architecture-decision.example.json` | `architecture-decision.schema.json` | Valid |
| `work-package.example.json` | `work-package.schema.json` | Valid |
| `change-set.example.json` | `change-set.schema.json` | Valid |
| `validation-result.example.json` | `validation-result.schema.json` | Valid |
| `handoff.example.json` | `handoff.schema.json` | Valid |

Negative test requirements for later CI integration:

- Missing required ID must fail.
- Unsupported `contract_version` must fail.
- Unknown enum values must fail.
- A ChangeSet with no target/action/purpose must fail.
- A validation result with status `passed` but no described method must fail.
- A Handoff without target skill or context must fail.
- Requirement v2.0.0 without source/rule references or acceptance criteria must fail.
- Non-functional Requirement v2.0.0 without a measurable quality target must fail.
- Approved Requirement or RequirementsBaseline without approval evidence must fail.
- Requirement v2.0.0 with `priority=critical` but without an approved priority decision must fail.
- RequirementsBaseline with selected Profiles but no ProfileResolutionRecord reference must fail.
- Accepted business-rule candidate without a decision reference and a traceability gap without a gap reason must fail.
