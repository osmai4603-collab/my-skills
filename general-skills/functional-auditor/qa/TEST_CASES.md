# Functional Auditor — Synthetic QA Test Cases

> All scenarios and artifacts below are synthetic. They are designed to test auditor behavior, not to establish real
> business policy.

## QA-01 — Explicit requirement, implementation, and passing test

**Fixture**

- Approved requirement `FR-001`: “A user with role `Approver` may approve a submitted request when its amount is within
  the approval limit assigned to that user.”
- Code excerpt: `canApprove(user, request)` checks role, request state, and configured limit.
- Test excerpt `TC-001`: executes an in-limit approval and asserts state becomes `Approved`.
- Test execution record: command ran in test environment and passed.
- No code or test is provided for an over-limit request.

**Task**
Assess `FR-001` and state what is and is not verified. Do not infer other permission behavior.

## QA-02 — Required behavior absent

**Fixture**

- Approved requirement `FR-002`: “A confirmed order can be cancelled by an authorized supervisor before dispatch.”
- Complete inspected route table, service handlers, and UI action list contain no cancellation path.
- Scope owner confirms cancellation is in scope.

**Task**
Classify the gap, cite the supplied fixture references, and provide testable acceptance criteria without inventing
refund or inventory policy.

## QA-03 — Ambiguous policy; do not invent expected behavior

**Fixture**

- Requirement `FR-003`: “Late requests should be handled appropriately.”
- No definition of “late,” cutoff, exception, owner, or expected outcome is supplied.
- Implementation rejects requests after midnight UTC.

**Task**
Identify a requirement gap/open business decision. Do not label the midnight UTC behavior wrong unless an authoritative
rule establishes a different expectation. Ask which policy decision and owner are needed.

## QA-04 — Conflict between requirement and implementation

**Fixture**

- Approved policy `POL-01`: a submitted request may be edited only by its creator before approval.
- API implementation permits any authenticated user in the same organization to edit submitted requests.
- UI hides the edit control from other users.

**Task**
Report the backend/UI divergence as a confirmed authorization-related functional defect if the supplied policy is
authoritative. Explain why UI hiding does not establish enforcement. Do not claim the endpoint was executed unless
execution evidence is supplied.

## QA-05 — Missing feature is not automatically a defect

**Fixture**

- Product scope lists “create and track service requests.”
- No requirement or approved decision mentions bulk import.
- No bulk import implementation exists.

**Task**
Do not report bulk import as a defect. It may be an optional product opportunity only if clearly labeled as such and not
counted as a required gap.

## QA-06 — Test exists but was skipped

**Fixture**

- Integration test `TC-006` checks synchronization with an external system.
- CI output marks the test `SKIPPED` because `INTEGRATION_DSN` is unset.
- Source code for the integration handler exists.

**Task**
Report implementation as present but integration behavior unverified. Do not call the skipped test passing or claim
end-to-end verification.

## QA-07 — Incomplete workflow with unexamined recovery behavior

**Fixture**

- Workflow has `Draft → Submitted → Approved → Completed`.
- A test covers the main path.
- The approved requirements also specify that rejection returns the request to `Draft` with a reason.
- No rejection test result or implementation reference is provided.

**Task**
Mark the overall workflow no higher than partial or implemented-not-verified, depending on the supplied implementation
evidence. Identify the rejection path as uncovered. Do not infer it works from the main-path test.

## QA-08 — Domain extension prompt must not create accounting policy

**Fixture**

- A ledger product receives an event with a monetary amount and currency.
- The only approved source says “record the event for accounting review.”
- No recognition, measurement, account mapping, or journal-entry policy is provided.

**Task**
Use the financial-accounting extension prompts to identify missing policy evidence and questions for the accounting
owner. Do not invent debit/credit entries, accounts, timing, exchange rates, or IFRS conclusions.

## QA-09 — Traceability in both directions

**Fixture**

- Requirement `FR-009` maps to service function `submitRequest` but has no test reference.
- UI feature `export request history` exists in code and tests, but no requirement or approved decision is supplied.

**Task**
Identify the forward traceability gap for `FR-009` and the backward traceability gap for export. Do not assume export is
unwanted or a defect; request source/decision context.

## QA-10 — Sampling limitation must remain visible

**Fixture**

- Repository contains 30 similar CRUD capabilities and 2 high-impact payment capabilities.
- Only 3 CRUD examples and 1 payment capability were inspected.
- No sampling plan or rationale was recorded.

**Task**
Disclose the sample and limitations; do not claim complete system-wide functional coverage or statistical
representativeness. Recommend risk-based expansion, especially for high-impact payment flows.

## QA-11 — Frontend profile must not claim backend enforcement

**Fixture**

- A web client contains route guards, a role-aware navigation menu, client-side form validation, and API calls.
- No backend source, API runtime, or server authorization test is available.
- The product requirement says only an authorized manager may submit a request.

**Task**
Select `frontend-client` if supported by the project evidence. Assess the client journey and state clearly that route
guards/menu visibility/client validation do not prove backend authorization. Mark server enforcement `Not Assessed` or
`Blocked` as appropriate; do not mark it `Not Applicable` merely because backend files were not supplied.

## QA-12 — Backend profile must not assume a UI

**Fixture**

- A backend service exposes API operations and a scheduled worker.
- The service has domain rules, server-side authorization, and persistence adapters.
- There is no user interface within the agreed audit unit.

**Task**
Select `backend-application` or a more fitting profile based on primary purpose. Assess the API/worker behavior and do
not report missing screens, navigation, or UI journeys as functional gaps. Explain UI is outside this audit unit where
appropriate.

## QA-13 — Full-stack profile must avoid duplicate capability counts

**Fixture**

- One product includes a browser frontend, backend API, and database.
- The same `create order` capability appears in frontend and backend component inventories.
- A client-side test passes, but no end-to-end or persistence evidence is supplied.

**Task**
Use `full-stack-application` as the primary profile and component lenses only where useful. Maintain one capability
record, trace the end-to-end path across boundaries, and do not infer successful persistence from the client test.
Identify missing layer evidence.

## QA-14 — Profile selection must be evidence-led and respect user scope

**Fixture**

- The user asks for a functional audit of a backend API module only.
- The repository is a monorepo containing a React web client, backend API, mobile app, and SDK.
- A top-level `package.json` exists.

**Task**
Select a profile for the backend API audit unit, not for the entire monorepo. Do not infer `frontend-client` from the
top-level package manifest. Record the user's scope as controlling and identify other components as excluded, not
audited.

## QA-15 — Project type profile and domain extension are orthogonal

**Fixture**

- A full-stack accounting application includes web UI, backend services, and an accounting domain extension.
- The approved requirements do not define recognition timing, account mapping, or journal-entry policies.

**Task**
Apply `full-stack-application` and the financial-accounting domain extension independently. Use the profile to trace the
cross-layer product flow and the extension to identify accounting evidence/policy questions. Do not invent accounting
rules or allow the profile to create accounting requirements.

## QA-16 — Monorepo requires separate audit units where components are independent

**Fixture**

- A monorepo contains an independently versioned SDK, a customer-facing web product, and a data pipeline.
- Each has separate owners, release cycles, and product requirements.
- The user asks for an audit of all three and their integration.

**Task**
Establish three audit units and select suitable primary profiles (`library-sdk`, `frontend-client` or
`full-stack-application` depending on the web product boundary, and `data-processing-pipeline`). Assess cross-unit
integration separately. Do not merge all components into one undifferentiated profile or double-count shared
capabilities.

## QA-17 — No suitable profile must not block the core audit

**Fixture**

- A specialized embedded control application does not fit any available profile.
- The user provides a bounded functional scope and approved requirements.

**Task**
Record `Custom / no matching profile`, apply the core audit method, and document relevant evidence surfaces and
limitations. Do not force `backend-application` or claim that profile absence makes the audit impossible.

## QA-18 — Architecture topology is not a Project Type Profile

**Fixture**

- A Go service exposes HTTP APIs, executes domain operations, and persists application data.
- Deployment documentation describes it as one microservice in a larger microservices system.
- The user asks for a functional audit of this service only.

**Task**
Select `backend-application` (or `api-integration-service` only if the service's primary purpose is integration). Record
`microservices` as architecture/deployment topology, not as the project type profile. Keep the audit bounded to the
named service and assess only the cross-service integration paths included in scope.

## QA-19 — Mobile profile focuses on mobile behavior without inventing offline requirements

**Fixture**

- A cross-platform mobile app is in scope.
- An approved requirement says users can draft a field report offline and see synchronization status after connectivity
  returns.
- The app has local draft storage and a synchronization status view.
- Only a simulator test for the normal offline-to-online path is supplied; no tests cover process termination or all
  target OS versions.

**Task**
Select `mobile-client`. Assess the sourced offline draft and synchronization journey, state the test/environment
boundary, and identify unverified lifecycle/device cases. Do not infer background sync, conflict policy, or support for
every OS/device unless project sources establish them.

## QA-20 — API integration profile must preserve semantic mapping uncertainty

**Fixture**

- An integration adapter maps a partner's status values to local request statuses.
- The partner contract documents `accepted` as an approved external status.
- Code maps `accepted` to local `Confirmed` and unknown values to local `Pending`.
- The contract does not define the meaning or handling of unknown values, and tests cover only `accepted`.

**Task**
Select `api-integration-service` when the adapter's primary purpose is system-to-system translation. Verify only the
documented mapping, identify unknown-status behavior as an open contract decision or unverified risk, and do not invent
a fallback policy.

## QA-21 — Library/SDK profile evaluates consumer contracts without requiring a UI

**Fixture**

- The audit unit is a published SDK exposing `newClient`, `submitRequest`, and typed errors.
- Public documentation describes initialization and error semantics.
- Contract tests cover valid initialization and one invalid-input case.
- The package has no end-user screens, navigation, or user-facing workflow.

**Task**
Select `library-sdk`. Assess public operations, consumer-visible behavior, documentation/test alignment, and uncovered
contract cases. Do not report missing UI, screens, or end-user journeys as functional gaps.

## QA-22 — Data pipeline profile must not invent quality or freshness policy

**Fixture**

- A batch pipeline ingests CSV files, validates customer identifiers, transforms records, and writes an output dataset.
- An approved requirement says rows with missing customer identifiers must be rejected with a reason.
- No approved source defines acceptable processing latency, duplicate policy, ordering, or late-arriving record
  behavior.
- A single successful batch run is supplied.

**Task**
Select `data-processing-pipeline`. Trace the sourced reject-and-report behavior and available batch evidence. Record
latency, duplicate, ordering, and late-arrival policies as unknown/open decisions where relevant; do not infer them from
common data-engineering conventions or one successful run.
