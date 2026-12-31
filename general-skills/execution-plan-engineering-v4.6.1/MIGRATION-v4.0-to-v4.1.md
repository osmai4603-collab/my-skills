# Migration Guide — v4.0.0 to v4.1.0

## 1. Purpose

This guide migrates a v4.0.0 planning bundle to the hardened v4.1.0 contract and validation model. Preserve the original plan folder unchanged; migrate into a new versioned folder and retain the source hash.

## 2. Schema transitions

| Artifact | v4.0.0 | v4.1.0 |
|---|---|---|
| Execution Plan Manifest | 2.0.0 | 2.1.0 |
| WorkPackage Contract | 1.0.0 | 1.1.0 |
| Execution Contract | 1.0.0 | 1.0.0 |
| Verification Contract | 1.0.0 | 1.0.0 |
| Execution / Verification / Completion records | 1.0.0 | 1.0.0 |

## 3. Required migration operations

1. Copy the complete plan bundle to a new migration target; do not overwrite the v4.0.0 source.
2. Update Manifest `schema_version` to `2.1.0`.
3. Update each WorkPackage contract `schema_version` to `1.1.0`, its manifest `contract_ref.schema_version`, and all EC/VC/record references that pin the WorkPackage schema. Keep EC/VC schema versions at `1.0.0`.
4. Add `work_purpose` to every WorkPackage: `DELIVERY` requires one or more requirement refs; `ENABLER` without direct requirement refs requires a specific `enabler_rationale`.
5. Add requirement mapping to acceptance criteria so every `IN_SCOPE` requirement traces to at least one WorkPackage and one acceptance criterion. Do not invent mappings; mark unresolved items and keep the plan out of baseline.
6. Convert every risk entry to the typed risk schema. For each assessed risk, populate all six factor scores, independently recompute the weighted score, set the mandatory escalation floor, link current passing evidence, and define required HIGH/CRITICAL controls. Use `UNASSESSED` / `UNKNOWN` with limitations when source information is insufficient.
7. Add `risk_register_assessment`. A plan can be baselined only when it is `COMPLETE`, reviewed, timestamped, and evidence-backed.
8. Reassess PG0–PG8. A gate may be `PASS` only with a named reviewer, timezone-aware timestamp, no blockers, current PASS evidence, and evidence-to-gate reverse linkage. Do not carry historical PASS states forward.
9. Re-evaluate schedule waves. Every prerequisite must be in an earlier wave; dependent items cannot share a wave. A `SEQUENTIAL` wave contains one WorkPackage; `PARALLEL_CONDITIONAL` requires explicit conditions.
10. Update all record references and Completion Decisions to exact `id + contract_revision + schema_version`. Recheck separate-reviewer independence against all referenced executors.
11. Re-run schema catalog validation, validator tests, and baseline validation. Keep the plan `DRAFT` or `READY_WITH_OPEN_ITEMS` until all blockers are resolved.

## 4. Multi-contract support

A WorkPackage may have more than one Execution Contract and more than one Verification Contract. The manifest must list every contract with its immutable version reference. The union of its Verification Contract coverage must cover all WorkPackage acceptance criteria. Completion Decisions pin the specific EC and VC used for the accepted attempt.

## 5. Non-inherited qualification

A v4.0.0 baseline, prior gate PASS, prior evidence registry, or v3.2.0 behavioral campaign does not qualify v4.1.0. The migrated plan and skill release must be revalidated.
