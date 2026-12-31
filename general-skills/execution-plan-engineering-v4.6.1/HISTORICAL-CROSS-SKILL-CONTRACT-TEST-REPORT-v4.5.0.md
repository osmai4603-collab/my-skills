# Cross-Skill Contract Test Report — EPE 4.5.0 × Execution Safety 3.4.0

**Result:** `20/20 PASS` (individual test execution)  
**Level:** Synthetic contract/integration validation  
**Live agent execution:** `NOT_RUN`

## Findings that drove the patch

The v4.4/3.3 baseline exposed three material integration defects: source-contract path traversal could be attempted by the intake generator; multiple Execution Contract control fields were omitted from the TCA handoff; and the Execution Record validator accepted actions and file changes that contradicted the frozen permission boundary.

## Fixes in v4.5/3.4

- TCA Intake 1.1.0 projects executor constraints, dependency readiness, environment requirements, tool requirements, execution strategy, resource constraints and approval gates.
- Intake generation checks safe in-bundle paths, symlink resolution, exact contract identity/revision/schema and WorkPackage assignment before reading source contracts.
- Execution Safety checks the exact source hashes and all projected control fields, including the newly added fields.
- Execution Record validation rejects actions that are prohibited or not exactly permitted; changes outside ALLOW_LIST; DENY_LIST/protected-resource matches; disallowed operations; missing required outputs; unsafe output paths; and output digest mismatch.
- Approval-gated actions require the matching frozen approval reference in `approval_refs`; explicit scope expansion requires its handoff reference and matching recorded approval reference.

## Test inventory

| Test | Purpose | Result |
|---|---|---|
| 01 | Generate and validate TCA Intake 1.1.0 | PASS |
| 02 | Project all seven additional control fields | PASS |
| 03 | Reject path traversal | PASS |
| 04 | Reject manifest revision mismatch | PASS |
| 05 | Reject execution-authority grant | PASS |
| 06 | Reject intake projection tampering | PASS |
| 07 | Reject source contract mutation after intake | PASS |
| 08 | Accept valid scoped Execution Record | PASS |
| 09 | Reject prohibited action | PASS |
| 10 | Reject out-of-allow-list change | PASS |
| 11 | Reject disallowed operation | PASS |
| 12 | Require mandatory outputs | PASS |
| 13 | Reject output digest tampering | PASS |
| 14 | Validate Verification Record and evidence index | PASS |
| 15 | Reject modified evidence | PASS |
| 16 | Reject incorrect reviewer identity | PASS |
| 17 | Ensure source plan bundle remains valid | PASS |
| 18 | Require approval reference for gated action | PASS |
| 19 | Reject gate without contract approval reference | PASS |
| 20 | Reject duplicate approval references | PASS |

Tests used a disposable synthetic sales-contract fixture and local validators. They do not invoke an actual editor agent, execute arbitrary repository changes, authenticate the approval issuer, or enforce a host OS sandbox. The record validator confirms consistency between records and declared contracts; it cannot independently prove that the reported actions occurred exactly as stated.
