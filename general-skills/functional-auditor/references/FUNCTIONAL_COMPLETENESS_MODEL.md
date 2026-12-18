# Functional Completeness and Readiness Assessment Model

> Model version: 1.0.0  
> Applies to: capability-level assessment and functional readiness decisions.

## 1. Purpose and governing rules

Use this model to make capability coverage judgments repeatable and auditable. Assess the behavior required by the
system's approved purpose and sources; do not import customary features or domain rules merely because other products
commonly provide them.

The unit of assessment is a **business capability in a defined scope**, not a screen, endpoint, class, or repository
folder. Split a capability into smaller outcomes when one status would hide materially different behavior. Keep parent
and child capability IDs linked. Project Type Profiles may help discover relevant evidence surfaces and scenarios, but
they do not define capabilities, create requirements, alter verification gates, or contribute to capability scores.
Apply this model only after the audit scope and profile applicability have been established.

A capability may be considered complete only against its **applicable** requirements and scenarios. Record why a
scenario is applicable or not applicable. Do not use a high average score to conceal a critical missing behavior.

## 2. Capability assessment record

Create one record per capability, using a stable ID such as `CAP-001`.

| Field | Required content |
| --- | --- |
| Capability ID and name | Stable identifier and domain wording |
| Business outcome | Observable outcome the capability is intended to produce |
| Scope | Included actors, workflows, entities, channels, and integrations |
| Authoritative sources | Requirements, approved decisions, policies, contracts, or stakeholder confirmations |
| Criticality | Critical / High / Medium / Low, with business rationale; do not infer solely from code complexity |
| Child capabilities | IDs of decomposed capabilities, if applicable |
| Applicable scenarios | Scenario IDs and applicability rationale |
| Exclusions | Explicitly out-of-scope behavior and source/owner |
| Open decisions | Unresolved policy or requirements questions |
| Evidence references | Evidence IDs defined in `EVIDENCE_AND_TRACEABILITY_MODEL.md` |
| Status | One of the canonical statuses below |

## 3. Canonical status model

Use exactly one primary status per capability or requirement. Add a short rationale and evidence references.

| Status | Definition | Permitted conclusion |
| --- | --- | --- |
| `Verified Complete` | All applicable mandatory requirements and acceptance criteria are traced; required scenarios are supported by adequate evidence; no unresolved critical gap or decision remains in scope. | Complete for the defined scope and evidence boundary only. |
| `Implemented — Not Verified` | Relevant implementation is present, but required runtime, integration, acceptance, or other verification evidence is missing or insufficient. | Do not call complete or release-ready. |
| `Partially Implemented` | Some required behavior exists, but one or more applicable requirements, paths, rules, or outcomes are missing or incomplete. | Partial; list the missing elements. |
| `Not Implemented` | An explicitly required behavior has no implementation evidence in the inspected scope. | Missing; state search/inspection limits. |
| `Not Assessed` | The capability was not reviewed or the available evidence was not sufficient to make a bounded assessment. | No positive or negative conclusion. |
| `Blocked` | Assessment or implementation verification cannot proceed because of an identified dependency, access, environment, or unresolved decision. | State blocker, owner, and what would unblock it. |
| `Not Applicable` | The capability or scenario is explicitly outside the agreed scope or demonstrably irrelevant. | Must include the scope rationale and source; never use to hide missing evidence. |

### 3.1 Mapping older status labels

When consuming older reports, map `complete` to `Verified Complete` only if all gates in Section 4 are satisfied.
Otherwise map it to `Implemented — Not Verified` or `Partially Implemented`, as the evidence supports. Map `absent` to
`Not Implemented` only when the behavior is explicitly required and inspection scope is adequate. Preserve the original
status in notes when migration could change its meaning.

## 4. Verification gates for `Verified Complete`

A capability may receive `Verified Complete` only when each applicable gate below is satisfied or explicitly marked `Not
Applicable` with rationale:

1. **Requirement baseline:** expected business outcome and applicable requirements are identified, sourced, and
   sufficiently unambiguous to test.
2. **Traceability:** every mandatory requirement maps to implementation evidence and one or more verification scenarios;
   every material in-scope implemented behavior maps to a requirement or approved decision, or is flagged as
   undocumented behavior.
3. **Main and alternate paths:** the primary success path and applicable alternate paths reach valid, observable
   outcomes.
4. **Rules and validation:** applicable rules, calculations, constraints, and validation points are traced to their
   authoritative source and checked at the correct enforcement boundary.
5. **Lifecycle and state:** relevant creation, update, approval, rejection, cancellation, correction, reversal,
   terminal, and reopen paths are covered where applicable.
6. **Roles and data scope:** relevant actors, permissions, ownership, and data boundaries are verified at enforcement
   points; UI visibility alone is insufficient.
7. **Exceptions and recovery:** material negative, boundary, duplicate, partial-failure, retry, and recovery scenarios
   are covered where applicable.
8. **Integration and outputs:** downstream effects, status synchronization, reports, notifications, and external
   contracts are consistent with the intended outcome where applicable.
9. **Verification evidence:** the evidence is adequate for the claim. Static code inspection alone cannot establish
   runtime behavior; unit tests alone cannot establish end-to-end behavior.
10. **No blocking unknowns:** no unresolved ambiguity, source conflict, or decision could materially change whether the
    capability works as required.

A gate can be satisfied by different evidence types depending on the claim. Do not force an expensive end-to-end test
for an irrelevant scenario; do not substitute a unit test for an integration claim.

## 5. Scenario coverage model

Build a scenario set for each capability. Include applicable categories, not a mechanical checklist of irrelevant cases.

| Scenario category | Typical question |
| --- | --- |
| Main success | Does the intended outcome occur under normal preconditions? |
| Alternate path | Do valid alternative choices and branches work? |
| Validation / negative | Are invalid inputs and prohibited actions rejected correctly? |
| Boundary | Are limits, date edges, empty/maximum values, and thresholds handled according to sourced rules? |
| Authorization | Are actor, role, ownership, tenant, and approval boundaries enforced? |
| Lifecycle | Are valid state transitions and terminal/correction paths supported? |
| Concurrency / duplication | Can repeated or conflicting actions produce duplicate or inconsistent business outcomes? |
| Failure / recovery | What happens after timeout, partial completion, rejection, cancellation, or retry? |
| Integration | Are identifiers, meanings, statuses, and outcomes preserved across system boundaries? |
| Outputs / reporting | Do user-visible outputs reflect the underlying business records and rules? |
| Usability / accessibility | Can the intended user understand and complete the flow using the tested interaction modes? |

Record `Scenario ID`, preconditions, actor, action, expected result and source, observed result, test method, evidence
ID, status, and applicability rationale.

## 6. Optional quantitative scoring

A score is optional and must never replace statuses, findings, or evidence. Lack of access or incomplete inspection is
`Not Assessed` / `Blocked`, not a zero score. Do not publish a composite percentage unless the denominator, applicable
scope, and weighting method are disclosed.

If a numeric score is requested, assess each applicable dimension from 0 to 4:

| Score | Meaning |
| --- :| --- |
| 0 | The explicitly required behavior is demonstrably absent after adequate inspection of the defined scope |
| 1 | Initial or very limited support; major required paths are missing |
| 2 | Partial support; material gaps remain |
| 3 | Substantially implemented and supported by relevant evidence; limited non-blocking gaps remain |
| 4 | Applicable acceptance criteria and scenarios are verified with evidence adequate to the claim |

Suggested dimensions: requirement coverage; workflow/use-case coverage; business rules and validation; lifecycle and
state transitions; actor and data-scope enforcement; exception and recovery behavior; integration and outputs;
verification evidence.

Scoring rules:

- Define applicable dimensions before scoring. Mark `N/A` with rationale and exclude them from the denominator.
- Use project-approved weights where they exist. If no approved weights exist, report dimension scores without a
  composite score; do not invent weights and present them as objective.
- Show the numerator, denominator, weights, and evidence boundary for any composite.
- A critical mandatory gap, unverified critical rule, or unresolved decision that could materially change the outcome
  blocks a `Functionally Ready` verdict regardless of average score.
- Never interpret a score as a probability of correctness or production readiness.

## 7. Capability roll-up rules

When aggregating child capabilities:

- A parent is `Verified Complete` only when all in-scope mandatory children are `Verified Complete` and no parent-level
  requirement remains uncovered.
- A parent is `Partially Implemented` when one or more mandatory children are partial, absent, or implemented but not
  verified.
- A parent is `Blocked` when a blocking dependency prevents a meaningful decision; still disclose any independently
  established gaps.
- A parent is not `Not Applicable` merely because one child is not applicable.
- Never average child scores to override a critical child failure.

## 8. Functional readiness verdict

Use a functional verdict, not a general production-readiness verdict:

| Verdict | Criteria |
| --- | --- |
| `Functionally Ready for Acceptance` | In-scope critical and high-priority capabilities are `Verified Complete`; remaining gaps are explicitly accepted, bounded, and non-blocking by an authorized owner. This is not production signoff. |
| `Conditionally Functionally Ready` | No known critical blocker remains, but bounded high/medium gaps, unverified items, or documented conditions require owner acceptance before release or use. |
| `Not Functionally Ready` | A critical requirement is missing/incorrect, an essential journey cannot complete, a material integrity/authorization issue exists, or a blocking business decision remains unresolved. |
| `Insufficient Evidence to Determine` | Scope, sources, access, or verification evidence are too incomplete to support a readiness conclusion. |

Always report separately: (a) verified capability coverage, (b) implementation that is not verified, (c) partial or
missing requirements, (d) blocked/not-assessed scope, and (e) accepted residual risks. A functional verdict must not
imply architecture, security, performance, deployment, or operational readiness.

## 9. Minimum completion statement

Every full report must state:

- assessment scope and excluded scope;
- count of capabilities by canonical status;
- critical/high capabilities and their evidence status;
- applicable scenario coverage and untested scenarios;
- open decisions and blocked areas;
- evidence limitations;
- functional readiness verdict and its exact boundary.
