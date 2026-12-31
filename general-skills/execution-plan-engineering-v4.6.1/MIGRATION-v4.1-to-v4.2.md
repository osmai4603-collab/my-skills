# Migration Guide — v4.1.0 to v4.2.0

## 1. Migration posture

Migration is non-destructive. The original v4.1.0 bundle must remain unchanged. `migrate_v410_bundle.py` creates a separate copy, archives current contract revisions, increments active contract revisions, changes their status to DRAFT, updates the manifest, and marks the plan REPLANNING.

```bash
python execution-plan-engineering/validation/migrate_v410_bundle.py \
  <v4.1-plan-root>/execution-plan.json \
  <new-v4.2-plan-root>
```

Do not choose an output directory that already exists.

## 2. Version transitions

| Artifact | v4.1.0 | v4.2.0 |
|---|---:|---:|
| Skill | 4.1.0 | 4.2.0 |
| Plan Manifest | 2.1.0 | 2.2.0 |
| WorkPackage | 1.1.0 | 1.2.0 |
| Execution Contract | 1.0.0 | 1.0.0 |
| Verification Contract | 1.0.0 | 1.0.0 |
| Execution Record | 1.0.0 | 1.1.0 |
| Verification Record | 1.0.0 | 1.1.0 |
| Completion Decision | 1.0.0 | 1.1.0 |
| Execution Safety | 3.2.0 (transitional) | 3.3.0 (native TCA intake defined) |

## 3. What the migrator does

- Copies the entire source plan bundle to the specified new directory.
- Archives each active WorkPackage, Execution Contract and Verification Contract with content hash and old revision identity.
- Increments contract revisions and updates EC/VC pins to the new WorkPackage revision.
- Sets migrated contracts to DRAFT and plan status to REPLANNING; no approvals are carried forward.
- Creates WorkPackage 1.2.0 testability placeholders marked `MIGRATION_REQUIRES_HUMAN_REFINEMENT`.
- Adds SHA-256 digests for CURRENT file-based evidence when the evidence file exists; missing/unsafe evidence is superseded.
- Preserves existing operational records and their exact historic references.
- Writes `MIGRATION-REPORT-v4.2.0.json` with follow-up requirements.

## 4. Mandatory human work after migration

1. Replace every testability placeholder with a project-specific observable condition, pass condition and method. Quantitative criteria need explicit metric, operator, target, unit and context.
2. Add inherent and residual risk assessments, mitigation actions, owners and evidence. The migrator does not invent risk treatment.
3. Normalize decisions, assumptions, open questions and change records to Manifest 2.2.0 typed schemas. Migration aborts rather than silently discarding untyped legacy change records.
4. Review all evidence hashes; capture new evidence where missing or stale. Do not reset old hashes to bless changed content.
5. Review the new EC/VC revisions and reapprove all affected contracts through the authority defined by the project.
6. Run contract bundle validation, quality assessment, evidence integrity validation and PG0–PG8 again.
7. Only after all blockers are closed may the plan be assigned a new version and considered for a fresh baseline.

## 5. Historical compatibility

Old records may continue to point to archived v4.1.0 contracts. Their old schema versions are validated against the bundled legacy schemas. Historical records are evidence of what happened under the old contract; they are not automatically evidence for the newly revised contract.
