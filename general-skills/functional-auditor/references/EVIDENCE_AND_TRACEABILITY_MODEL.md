# Evidence and Requirements Traceability Model

> Model version: 1.0.0

## 1. Purpose

This reference defines how to identify, record, and connect requirements, business rules, implementation locations,
tests, execution results, and findings. Its purpose is to make every material conclusion independently reviewable.

Evidence supports a specific claim; it does not prove more than its scope. A source-code reference proves that code
exists at a location, not that it executed correctly. A passing test proves the assertions made by that test for the
observed run, not the completeness of the requirement set.

## 2. Stable identifiers

Use stable, unique IDs within one audit. Do not reuse IDs for different objects.

| Prefix | Object |
| --- | --- |
| `CAP` | Business capability |
| `FR` | Functional requirement |
| `AC` | Acceptance criterion |
| `ACT` | Actor or role |
| `UC` | Use case / user journey |
| `WF` | Workflow |
| `BR` | Business rule / invariant |
| `ENT` | Business entity |
| `ST` | State or transition |
| `INT` | Functional integration contract |
| `SCN` | Verification scenario |
| `TC` | Test case or test execution reference |
| `EV` | Evidence record |
| `FND` | Finding |
| `DEC` | Open or approved business decision |

Example IDs: `CAP-001`, `FR-014`, `BR-006`, `SCN-021`, `EV-009`, `FND-003`.

## 3. Traceability chain

For material functional behavior, maintain the following links where applicable:

`Business goal → Capability → Requirement / Business rule → Actor / Use case / Workflow → Implementation → Scenario /
Test → Evidence → Finding or acceptance decision`

Trace in both directions:

- **Forward:** Can each approved mandatory requirement be followed to implementation and verification evidence?
- **Backward:** Can each material implemented capability or behavior be tied to an approved requirement or decision?

A missing link is a traceability gap. It is not automatically a functional defect; classify it according to the evidence
and impact.

## 4. Traceability matrix

Use a row per meaningful mapping, not a single overloaded row for an entire feature.

| Requirement ID | Capability ID | Rule / use case / scenario | Implementation reference | Test reference | Evidence ID | Mapping status | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| FR-001 | CAP-001 | BR-001 / SCN-001 | `path/file.ext:Symbol` | `TC-001` | EV-001 | Verified | Scope of proof |

Allowed mapping statuses:

- `Mapped and verified`
- `Mapped — not verified`
- `Partially mapped`
- `No implementation found`
- `No test found`
- `Ambiguous requirement`
- `Conflicting sources`
- `Not applicable` (with rationale)
- `Not assessed`

Do not mark a row verified merely because a path, symbol, endpoint, or test name exists. Explain what the referenced
artifact demonstrates.

## 5. Evidence strength and claim boundaries

Use the following evidence classes. These are evidence types, not a universal quality ladder; select the type that can
support the claim being made.

| Class | Evidence type | Can support | Cannot establish by itself |
| --- | --- | --- | --- |
| `E0 — None` | No accessible evidence | A statement that evidence is absent from the reviewed scope | Intended or actual behavior |
| `E1 — Intended` | Approved requirements, policies, contracts, signed decisions, acceptance criteria | Intended behavior and source authority | That implementation matches it |
| `E2 — Static implementation` | Source code, schema, configuration, UI/API definitions, migrations | Presence and structure of implementation logic | Runtime execution, deployment wiring, or end-to-end correctness |
| `E3 — Component verification` | Relevant unit/component test source and actual recorded test result | Behavior asserted by the executed tests in their test boundary | Uncovered scenarios, live integration, production behavior |
| `E4 — Runtime integration` | Executed integration, API, end-to-end, sandbox, or controlled environment evidence | Observed behavior across the tested components and environment | Untested environments, production scale, or business acceptance |
| `E5 — Business acceptance` | Recorded UAT, owner approval, acceptance evidence, controlled operational walkthrough | Acceptance of the stated scenarios by the authorized business party | Broad correctness beyond the accepted scope or other technical readiness domains |

For each evidence item, identify the environment and execution date when applicable. A claim may require multiple
classes, and E5 does not replace technical evidence where technical behavior is in question.

### 5.1 Evidence record schema

Create an evidence register. One record per independently reviewable item.

| Field | Required content |
| --- | --- |
| Evidence ID | Stable `EV-*` identifier |
| Claim supported | The exact requirement, rule, scenario, or finding claim |
| Evidence class | E0–E5 |
| Source | Exact file, page, line, symbol, UI route, API operation, test, log, or artifact |
| Source authority | Approved / authoritative / implementation / test / stakeholder statement / unknown |
| Observation | What the source actually shows |
| Boundary | What it does not prove; scope and limitations |
| Environment and date | Required for runtime/execution evidence |
| Reproduction | Command, steps, inputs, fixture, and result when reproducible |
| Integrity | Commit/version, artifact identifier, or other provenance when available |
| Linked IDs | Requirement, scenario, test, finding, decision IDs |

Never invent line numbers, test results, commit identifiers, execution dates, or environment details.

## 6. Source authority and conflicts

For every material requirement or rule, record who or what authorizes it. Suggested authority categories:

1. Explicitly approved policy, contract, or decision by an authorized owner.
2. Approved product requirements and acceptance criteria.
3. Stakeholder explanation not yet formally approved.
4. Current implementation behavior.
5. Test expectation or fixture.
6. Industry convention or analyst inference.

This is not an automatic precedence order for every organization. Identify the project's declared source-of-truth
policy. If no precedence policy exists, report the conflict and request a decision; do not silently prefer whichever
source is easiest to inspect.

When sources disagree, create a `DEC-*` record with: conflicting statements, source references, potential impact,
decision owner, decision needed, and interim audit treatment.

## 7. Test evidence rules

For every test claim, distinguish:

- test exists;
- test was inspected;
- test command was executed;
- execution passed / failed / skipped / not run;
- execution environment and version;
- scenario actually covered;
- assertions and limitations.

A skipped integration test is not a passing integration test. A test suite's overall green status must not be
generalized to scenarios it does not assert. A manually reasoned scenario must be labeled `desk-reviewed` or `not
executed`, not `tested`.

## 8. Findings must link to evidence

Every finding must reference one or more `EV-*` records and the relevant `FR-*`, `BR-*`, `CAP-*`, or `SCN-*` IDs when
available.

Use the distinction:

- **Confirmed defect:** observed implementation behavior contradicts an authoritative expected behavior or invariant.
- **Functional gap:** an explicitly required behavior is absent or incomplete.
- **Traceability gap:** a requirement, implementation, or test link cannot be established.
- **Requirement gap:** expected behavior is not sufficiently specified to judge implementation reliably.
- **Unverified risk:** plausible concern without enough evidence to confirm a defect.
- **Open decision:** an authorized business decision is required.

For unverified risks, describe the evidence that raised the concern and the test or source needed to confirm it. Do not
write an unverified risk as an established defect.

## 9. Minimum evidence reporting

The report must disclose:

- evidence inventory and inaccessible sources;
- evidence classes used for critical findings and readiness claims;
- test execution status and skipped/not-run checks;
- traceability gaps in both directions;
- source conflicts and authority assumptions;
- known limits on reproducibility and runtime observation.
