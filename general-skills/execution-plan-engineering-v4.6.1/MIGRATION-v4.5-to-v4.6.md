# Migration Guide — v4.5.0 to v4.6.0

## 1. Migration policy

Migration is non-destructive. Preserve v4.5.0 plans, contracts, records and evidence as immutable history. Do not edit approved v4.5 contracts in place. Create a new contract revision and plan baseline for v4.6.

## 2. Contract changes

| Artifact | v4.5.0 | v4.6.0 | Migration action |
|---|---|---|---|
| EPE | 4.5.0 | 4.6.0 | Install new package separately |
| Execution Safety | 3.4.0 | 3.5.0 | Upgrade paired validator/skill |
| TCA Intake | 1.1.0 | 1.2.0 | Generate fresh intake from newly approved source contracts |
| Execution Contract | 1.0.0 | 1.1.0 | Create new revision; map action names to stable IDs and protected resources to typed paths |
| Execution Record | 1.1.0 | 1.2.0 | Do not rewrite historical records; new attempts use v1.2.0 |
| Verification Contract | 1.0.0 | 1.0.0 | No schema change |
| Plan Manifest | 2.2.0 | 2.2.0 | No schema change |

## 3. Required human refinement

For every Execution Contract 1.0.0:

1. Convert each `allowed_actions` string to `{action_id, description, approval_required}`. IDs must remain stable within the contract lineage.
2. Convert each approval gate from text `action` to exact `action_id` plus `approval_policy_ref`. Every `approval_required=true` action must have exactly one gate; every gate must point to an existing action. Resolve any text mismatch manually.
3. Convert each `protected_resources` description into a typed record with `resource_id`, descriptive text, explicit path patterns and operations. Do not infer path patterns from labels such as “Backend source code”; inspect the repository and confirm with the resource owner.
4. Add `path_match_policy=SEGMENT_AWARE_GLOB_V1` and `symlink_policy=DENY` to `write_scope`. Review each pattern under the new semantics.
5. Revise approval-required action and scope-expansion policies with the authorized approver. Configure external Ed25519 trust keys; do not store trust anchors in the project repository.
6. Approve the new Execution Contract revision. Regenerate TCA Intake 1.2.0; no approval or execution authorization is carried forward.

## 4. Execution Record migration

Historical Execution Record 1.1.0 remains readable, but is not valid evidence for a new v4.6 execution. New Execution Record 1.2.0 must:

- use stable action IDs and action-specific approval references;
- include `change_id` and `action_id` on every change;
- bind every produced output to a specific `change_id`;
- include signed approval evidence where required;
- include a signed sandbox workspace attestation and a separate OS filesystem-write audit log referenced by path and SHA-256;
- match attested changed paths to both `change_set` and actual Git status; validate the audit log schema, record/commit binding, and every applied path/operation/action_id event.

Do not fabricate approvals, trusted keys, sandbox attestations or clean-baseline claims. If the required external issuer or sandbox controller is unavailable, leave execution evidence `NOT_AVAILABLE` and do not mark the record verified.

## 5. Requalification

All affected plans must re-run structural/semantic validation and planning gates. All new v4.6.0 behavioral, editor-host, live Execution Safety and real-project audit campaigns must run against the exact immutable v4.6.0 distribution ZIP. v4.5.0 PASS results are historical only and are not inherited.
