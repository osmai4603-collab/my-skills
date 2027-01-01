# TCA-ADDENDUM-001 v1.0.0

**Title:** Contract Revision History, Evidence Integrity, Verification Aggregation and Change Lifecycle

**Status:** Draft release-level extension initially introduced for v4.2.0 and retained for v4.3.0

**Base specification:** `TCA-SPEC-001 v1.0.0` (preserved unchanged)

## 1. Purpose

This addendum closes implementation gaps discovered while validating v4.1.0. It does not silently revise the approved base specification; it defines additional release-level controls that apply to `execution-plan-engineering@4.2.0` and later compatible releases, including `execution-plan-engineering@4.3.0`, with `execution-safety@3.3.0` intake.

## 2. Immutable contract revision identity

A contract identity is `(contract_type, contract_id, contract_revision, schema_version)`. A plan has one active revision of each contract ID and may list any number of historical revisions in `contract_history`. Historical records may resolve only against an archive entry whose path, schema, revision and SHA-256 digest match. Approved contract files are never overwritten in place. A revision change resets the affected plan to `REPLANNING` and requires reapproval.

## 3. Evidence content integrity

Every CURRENT file, command-output or test-report evidence item must carry a SHA-256 digest. Validation recomputes the digest from the file resolved inside the evidence root. Missing, escaping, absent or changed artifacts cannot support PASS. Changed evidence is superseded; re-capture creates a new immutable evidence reference. Evidence can be bound to output artifact revisions through `artifact_revision_refs`.

## 4. Scoped verification sessions

A Verification Record represents one verification session against one exact Verification Contract revision. A PASSED session must produce results for all criteria covered by that contract; it is not required to claim coverage for criteria outside that contract. Every criterion result must be within that contract's `criterion_coverage`.

## 5. Multi-contract completion aggregation

A Completion Decision 1.1.0 selects one or more exact Execution Contracts and one or more exact Verification Contracts. It references Execution Records and Verification Records. For ACCEPTED:

- each selected Execution Contract has at least one successful record;
- each selected Verification Contract has at least one PASSED verification record;
- every mandatory WorkPackage criterion has a consistent aggregate PASSED/justified-N/A result across the sessions;
- evidence is CURRENT and hash-valid;
- no unauthorized deviation, unresolved item or blocking defect remains.

The aggregation policy is `ALL_REFERENCED_CONTRACTS_AND_MANDATORY_CRITERIA_MUST_PASS`. A result from one contract cannot compensate for failure or missing coverage in another selected contract.

## 6. Acceptance criterion testability

WorkPackage 1.2.0 requires testability metadata per criterion: classification, observable condition, pass condition and verification method. QUANTITATIVE criteria also specify metric, operator, target, unit and measurement context. A migration placeholder is explicitly non-operational and blocks approval until refined.

## 7. Typed decision and governance records

Manifest 2.2.0 uses typed schemas for decisions, assumptions, open questions and change records. Confirmed assumptions require evidence. Deferred questions require a decision reference. Open/invalidated assumptions and blocking open questions prevent baseline.

## 8. Risk lifecycle

The existing `score`/`level` remain the calculated inherent risk. `inherent_assessment` must agree with the calculated score. `mitigation_actions` record owners, statuses and evidence. `residual_assessment` records the post-treatment rating and independent review. Residual risk cannot be lower without completed, evidenced mitigations.

## 9. Change impact analysis

Every proposed post-baseline change receives a CR identifier and a non-mutating impact analysis. The analysis identifies affected requirements, direct and transitive WorkPackages, dependent contracts, evidence to revalidate, and planning gates to reopen. An approved change is applied through new immutable contract revisions; the impact report itself does not approve or mutate the plan.

## 10. Planning quality assessment

The quality assessor computes coverage, testability, contract presence, schedule assignment, risk treatment and (where sufficient estimates exist) critical-path diagnostics. A missing estimate remains unknown. Capacity conflicts are reported only against supplied capacity data; missing capacity is unassessed. The report is diagnostic and does not replace the gate reviewer or PG8 approval.

## 11. Native execution-safety intake

The native `TCA Execution Intake 1.0.0` preserves exact WorkPackage and Execution Contract references plus actions, scope, protected resources, failure, retry and recovery controls. It always declares `execution_authorized=false` and `authority_expansion_permitted=false`. `execution-safety` still performs its own repository/environment preflight and execution gates and emits Execution Record 1.1.0. The intake validator is not an execution authorization.

## 12. Qualification evidence

Behavioral and editor-host qualification are separate from schema/unit tests. v4.2.0 historically defined a 30-scenario behavioral campaign. v4.3.0 supersedes that campaign with 36 scenarios and executable adapters, and retains separate VS Code and Antigravity host protocols. A package cannot be labeled QUALIFIED until those campaigns have been executed by agents in those hosts and independently reviewed. A protocol, template or validator is not evidence of a completed campaign.


## 13. Architecture decision records

Material architecture/technology choices use a typed ADR 1.0.0. The record captures project evidence and profile, decision drivers, alternatives, evaluation method, trade-offs, reversibility, and security/operational impacts. Technology must be inferred from project nature and requirements rather than preselected by the skill. Weighted decision matrices require weights totaling 100, each alternative scored for every criterion, and the selected option must have the top score unless a reasoned override is recorded. APPROVED ADR evidence must resolve to CURRENT/PASS, in-root, SHA-256-valid evidence.

## 14. Independent TCA audit report

A separate auditor may emit TCA Plan Audit Report 1.0.0. Its validator checks frozen manifest identity/hash, exact coverage of all active WP/EC/VC revisions, all twelve TCA audit checks, summary/finding consistency and hash-valid evidence references. The report validator is not the auditor and does not itself establish independent review.

## 15. Execution Record verification at the safety boundary

Execution Safety validates `Execution Record 1.1.0` against the exact Intake pins. A successful record requires time-bounded execution data, recorded actions, no unauthorized deviations or unresolved recovery and SHA-256-verified output artifacts under the repository root. Retry attempts require explicit idempotency evidence. This validator establishes record/source integrity only; it cannot retrospectively prove the agent's real-world conduct.

## 16. Resource and duration baseline completeness

Every WorkPackage explicitly records a duration estimate or justified `NOT_APPLICABLE` disposition and a resource assessment of `ESTIMATED` or `NOT_REQUIRED`. `NOT_ESTIMATED` and `NOT_ASSESSED` remain valid draft states but block baseline. The quality assessor reports uncertainty, critical-path availability and capacity conflicts only when the required inputs exist.
