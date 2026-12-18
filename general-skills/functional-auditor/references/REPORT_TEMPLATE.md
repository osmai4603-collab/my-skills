# Functional Audit Report

> Audit date: YYYY-MM-DD  
> Skill version: 1.2.0  
> System / product: `<name>`  
> Scope: `<capabilities, modules, actors, or paths>`  
> Exclusions: `<explicit exclusions>`  
> Active role: Full Functional Auditor  
> Audit mode: Full / Focused  
> Primary Project Type Profile(s): `<profile ID/version, or Custom / no matching profile>`  
> Component profile(s): `<IDs/versions, or none>`  
> Profile selection confidence/rationale: `<summary>`  
> Architecture/deployment topology: `<separate facet, or unknown>`  
> Domain extension(s): `<name and version, or none>`  
> Mode: Audit-only / Authorized remediation

## 1. Executive Functional Assessment

- Business purpose and intended outcomes:
- User groups / principal actors:
- Overall functional condition:
- Capability status counts:
  - Verified Complete:
  - Implemented — Not Verified:
  - Partially Implemented:
  - Not Implemented:
  - Not Assessed:
  - Blocked:
  - Not Applicable:
- Critical / High / Medium / Low / Informational findings:
- Principal blockers and risks:
- Evidence, scope, and environment limitations:

## 2. Project Type Profile and Scope Fit

- Audit unit:
- Primary profile and version, or `Custom / no matching profile`:
- Component profiles and versions:
- Selection rationale and confidence:
- Architecture/deployment topology (separate from project type):
- User-authorized scope and precedence decisions:

| Profile dimension / surface | Profile source | Applicability state | Scope/evidence rationale | Evidence IDs / limitations |
| --- | --- | --- | --- | --- |

- Profile prompts excluded by scope or project evidence:
- Uninspected client/server/data/other components and impact:
- Confirmation that profiles did not create requirements or alter core statuses/gates:

## 3. Functional System Map

- Capabilities (`CAP-*`):
- Actors and roles (`ACT-*`):
- Requirements (`FR-*`):
- Use cases (`UC-*`):
- Workflows (`WF-*`):
- Rules and invariants (`BR-*`):
- Entities and states (`ENT-*`, `ST-*`):
- Integrations (`INT-*`):
- Outputs and reports:

## 4. Capability Coverage and Verification Gates

| Capability ID | Business outcome / source | Criticality | Applicable requirements / scenarios | Implementation evidence | Verification evidence | Status | Gaps / open decisions |
| --- | --- | --- | --- | --- | --- | --- | --- |

For each capability, note which verification gates passed, failed, were blocked, or were not applicable. Explain every `Not Applicable` decision.

## 5. Evidence Register

| Evidence ID | Claim supported | Class (E0–E5) | Exact source / environment | Observation | Claim boundary / limitation | Linked IDs |
| --- | --- | --- | --- | --- | --- | --- |

## 6. Requirements and Bidirectional Traceability

| Requirement ID | Capability ID | Rule / use case / scenario | Implementation reference | Test reference | Evidence ID | Mapping status | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |

- Orphan requirements:
- Implemented behavior without an approved source:
- Requirements without implementation:
- Implementation without test evidence:
- Tests not linked to a requirement/scenario:

## 7. Sampling and Assessment Limits

- Population identified:
- Sampling method: Risk-based judgmental / statistical / exhaustive / other
- Tier A — mandatory deep review:
- Tier B — representative review:
- Tier C — lightweight review:
- Selected items and rationale:
- Unexamined / inaccessible items:
- Sample expansion triggered by findings:
- Effect on confidence and readiness:

## 8. Findings

### FND-001 — `<title>`

- Classification:
- Severity:
- Confidence:
- Remediation priority:
- Affected capability / requirement / actor / workflow:
- Expected behavior and authoritative source:
- Actual behavior and evidence IDs:
- Business/user impact:
- Recommendation:
- Acceptance criteria / verification scenario:
- Decision owner or dependency:

## 9. Business Rules and Validation Review

| Rule ID | Rule / invariant | Authoritative source | Enforcement location | Verification evidence | Status / open decision |
| --- | --- | --- | --- | --- | --- |

## 10. Workflow, State, and Transition Review

| Workflow / entity | Current state or transition | Expected rule/source | Evidence | Gap / status |
| --- | --- | --- | --- | --- |

## 11. Roles, Permissions, and Data Scope Review

| Actor / role | Allowed action and scope | Enforcement point | Evidence | Gap / status |
| --- | --- | --- | --- | --- |

## 12. Exceptions and Recovery Scenarios

| Scenario ID | Failure / boundary condition | Expected result and source | Observed result | Evidence | Status |
| --- | --- | --- | --- | --- | --- |

## 13. Reports, Outputs, and Notifications

- Outputs reviewed:
- Source-to-output consistency:
- Trigger / recipient / delivery evidence:
- Gaps and limitations:

## 14. Functional Integration Review

| Integration ID | Source → target | Contract / mapping | Duplicate/replay behavior | Failure/recovery | Evidence / status |
| --- | --- | --- | --- | --- | --- |

## 15. Usability and User Journey Observations

Separate usability concerns from functional defects. Do not claim formal accessibility conformance without appropriate testing.

## 16. Prioritized Remediation Roadmap

| Priority | Finding ID | Required action | Decision owner | Dependencies | Verification / acceptance criteria |
| --- | --- | --- | --- | --- | --- |

## 17. Open Business Decisions and Unknowns

| Decision ID | Question / conflicting sources | Impact | Required owner | Evidence needed | Interim treatment |
| --- | --- | --- | --- | --- | --- |

## 18. Functional Readiness Verdict

Choose one:

- `Functionally Ready for Acceptance`
- `Conditionally Functionally Ready`
- `Not Functionally Ready`
- `Insufficient Evidence to Determine`

Rationale and exact scope boundary:

- Demonstrably supported capabilities:
- Partially supported capabilities:
- Implemented but not verified:
- Missing capabilities:
- Blocked / not assessed scope:
- Critical and high-priority blockers:
- Accepted residual risks and approving owner:
- Required next verification:

**Boundary statement:** This verdict concerns functional readiness only. It is not production signoff or a certification of architecture, security, performance, deployment, accounting/legal compliance, or operational readiness.
