# Migration Guide — v3.2.0 to v4.0.0

## 1. Breaking change

`execution-plan-engineering@4.0.0` replaces Plan Manifest 1.1.0 with 2.0.0 and replaces embedded task definitions with independent WorkPackage, Execution, and Verification contracts. Existing plans are not modified in place.

## 2. Required preservation

- Preserve the original plan directory and manifest unchanged.
- Record its checksum and source skill version.
- Preserve source, requirement, decision, risk, task, acceptance-criterion, and evidence identifiers wherever their meanings remain stable.
- Maintain a migration map from each legacy `task_id` to the new `work_package_id`.

## 3. Field mapping

| Legacy Manifest 1.1.0 | v4 target | Migration rule |
|---|---|---|
| `tasks[].task_id` | `work_package_id` | Preserve via explicit mapping; do not silently rename IDs. |
| `title`, `description`, `objective` | WorkPackage | Copy when present. |
| `scope` | WorkPackage `scope` | Split included/excluded only when source evidence supports it. |
| `requirement_ids` | `requirement_refs` | Resolve to exact requirement IDs and revisions. |
| `dependency_ids` | `dependency_refs` | Preserve dependency edges; add type/reason only if evidenced, otherwise mark unresolved. |
| `acceptance_criteria` | WorkPackage `acceptance_criteria` | Separate outcome conditions from verification procedures. |
| `verification_method` | Verification Contract | Move only when it describes how to prove a criterion. |
| `evidence_refs` / `completion_evidence_refs` | Verification Record / evidence registry | Historical evidence remains historical; do not promote stale evidence to current. |
| `owner_skill` / executor details | Execution Contract | Map to role/capabilities; do not hard-code an agent if not required. |
| `write_scope` / change constraints | Execution Contract | Preserve explicit constraints and protected resources. |
| `status` | lifecycle records | Do not map one legacy status into all four lifecycle dimensions. |

## 4. Missing data policy

Do not fabricate mandatory contract fields. If legacy data does not support a valid Execution Contract or Verification Contract, create a migration gap entry and leave the corresponding contract absent or DRAFT. Do not create an APPROVED contract from guesses. A WorkPackage can be drafted from supported task data, but baseline readiness remains blocked until the three contracts are complete and validated.

## 5. Requalification

All PG0–PG8 gates must be reassessed. Old PASS states and prior qualification evidence are historical references only. The migrated plan must pass schema, semantic, cross-contract, evidence, and operational checks under v4.0.0.
