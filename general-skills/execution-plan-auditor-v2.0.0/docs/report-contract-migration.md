# Report Contract Migration — 1.0.0 to 2.0.0

The 2.0.0 report contract is a major version because positive verdict and baseline-readiness semantics are stricter.

Required report changes:

- Set `schema_version` to `2.0.0`.
- Add `audit_context` and record host/mode/reviewer/independence.
- Add `applicability_rationale` to every criterion check.
- Derive `mandatory` from `profiles/profile-policy.json`; do not copy a prior report's boolean without recomputation.
- Add `blocking` and `blocking_rationale` to every finding.
- Add `assessed_by` to each planning gate; add `decision_authority` and `decision_reference` when PG8 is PASS.
- Add `locator_type` and `gate_refs` to evidence records; record revision/collection time and SHA-256 where required.
- For `read_only_preservation=CONFIRMED`, add both `scope.read_only_snapshot_ref` and `scope.read_only_verification_ref`; the evidence index must contain `SOURCE_TREE_SNAPSHOT` and `READ_ONLY_VERIFICATION` local files with matching hashes and tree identities.
- For `PLAN_CHANGE_IMPACT`, add `change_impact` with previous audit locator/hash and every affected criterion/task/requirement/gate.

A `PLAN_BASELINE_READY` validation also requires `--evidence-root`, `--source-root` and `--source-snapshot`; the validator rechecks the current source tree against the exact pre-audit snapshot.

Do not mechanically convert a v1.0.0 positive verdict into v2.0.0. Reassess all mandatory criteria and evidence links against the new policy. A legacy report can be retained as historical input, but it is not accepted as a v2.0.0 validated audit report.
