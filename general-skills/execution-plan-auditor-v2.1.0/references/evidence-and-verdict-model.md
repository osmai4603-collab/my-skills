# Evidence and Verdict Model — v2.1.0

## 1. Evidence record

Every material claim must identify evidence that was actually inspected. Record at minimum: evidence ID, type, locator type, locator, producer, collection time, environment, source revision or SHA-256, result, limitations, and explicit criterion/gate/finding references.

`CURRENT` means the reviewer opened/read the evidence and confirmed it applies to the exact audited revision or an explicitly justified immutable baseline. A filename, link, registry entry, plan assertion or status label alone does not establish currency or support.

## 2. Locator types

- `LOCAL_PATH`: relative path under the declared evidence root. Absolute paths, `..`, symlink escapes and missing files are rejected. For current local evidence, record SHA-256 and validate it.
- `ARTIFACT_ID`: stable internal artifact/reference identifier that was actually inspected through the available file/project system.
- `URI`: external or network address. The auditor must not fetch it automatically. It cannot be marked `CURRENT` unless the inspected content is preserved as a local snapshot and represented by a `LOCAL_PATH` evidence record.

## 3. Required bidirectional links

- A VERIFIED criterion references at least one CURRENT/PASS evidence item.
- That evidence item explicitly lists the criterion in `criterion_refs`.
- A PASS planning gate references CURRENT/PASS evidence that lists the gate in `gate_refs` and at least one relevant criterion from `gate-criteria-map.json` in `criterion_refs`.
- Findings reference assessed criteria and evidence; criterion and evidence records point back to the finding.

## 4. Verification states

| State | Meaning |
|---|---|
| `VERIFIED` | Current, relevant evidence directly supports the expected outcome. |
| `PARTIALLY_VERIFIED` | Some required aspects have been checked, but material coverage is incomplete. |
| `NEEDS_VERIFICATION` | Evidence or a required check is missing. |
| `NOT_ASSESSED` | The reviewer did not assess the criterion. |
| `BLOCKED` | Access, authority, source or prerequisite prevents assessment. |
| `NOT_APPLICABLE` | Criterion does not apply to the bounded scope; substantive rationale required. |

Absence of evidence is never evidence of absence. A planned test is not a test result. A PASS report is not automatically suitable evidence for every criterion it mentions.

## 5. Profile-derived mandatory status

`profiles/profile-policy.json` and `references/criteria-catalog.json` are authoritative. The report's `mandatory` value is checked against policy and cannot override it. Any policy/catalog mismatch is a package integrity failure and blocks report validation.

## 6. Finding classification

Every finding carries an explicit `blocking` boolean and a substantive `blocking_rationale`. CRITICAL and HIGH findings must always be blocking. A MEDIUM finding may be blocking when its actual impact prevents a safe/valid baseline; severity labels alone do not replace impact analysis.

## 7. Verdict precedence

1. Confirm audit identity, scope, profile and compatibility.
2. Check data integrity, authorization, semantic loss, hard risk triggers and other hard blockers.
3. Reconcile evidence and profile-mandatory criteria.
4. Validate PG0–PG8 and handoff/change-impact contracts where required.
5. Run the machine report validator.
6. Assign verdict and readiness separately.

A score or weighted average can never override a blocking finding, unresolved mandatory criterion, invalid gate evidence or unauthorized decision.

## 8. Baseline readiness

Only `FULL_PLAN_AUDIT` may declare `PLAN_BASELINE_READY`. It requires all 75 criteria, all applicable mandatory criteria VERIFIED, justified N/A decisions, PG0–PG8 PASS with mapped current evidence, PG8 decision authority/reference, COMPATIBLE planner contracts, no unavailable sources or unassessed material areas, confirmed read-only preservation, an auditor independent of plan authorship, no blocking findings and a passing report validator.

A confirmed read-only claim requires two evidence records: `SOURCE_TREE_SNAPSHOT` and `READ_ONLY_VERIFICATION`. The first stores the pre-audit `snapshot_readonly.py snapshot` JSON; the second stores the machine-readable output of `snapshot_readonly.py verify --output`. Both must be local CURRENT/PASS evidence with SHA-256 and must be linked through `scope.read_only_snapshot_ref` and `scope.read_only_verification_ref`. The verifier record must reference the exact snapshot-file hash and show matching baseline/current tree hashes with no added, removed or changed entries. Final report validation must receive `--evidence-root`, `--source-root` and the exact `--source-snapshot` file; it rechecks the current source tree against the captured snapshot. A bare boolean or manually written PASS log is insufficient.

Readiness is not execution authorization, production approval or parallel-execution permission. `execution_authorization` is always `false`.
