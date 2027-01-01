# Migration Guide — v4.9.0 to v5.0.0

## Breaking changes

1. Current Inter-Skill Handoff is 3.0.0. It requires `work_package_revision`; `task_id` is not accepted as a current field.
2. Current Verification Record is 2.0.0. It requires plan identity and WorkPackage revision and contains no completion decision.
3. A separate Completion Decision 1.0.0 is mandatory for closure. It must reference the exact Verification Record file by ID, relative path, and SHA-256.
4. Current registry is `shared/CONTRACT-REGISTRY-v5.0.0.json`. Historical v4.9 registry remains under `shared/legacy/`.
5. Suite/skill versions are 5.0.0. Current skill references resolve through the package root; the complete suite package must be available for shared contracts.

## Migration steps

1. Freeze and checksum the v4.9 plan bundle and all evidence. Do not edit historical artifacts.
2. Use the current plan manifest as source; preserve `work_package_id` and contract revisions. Resolve any legacy `task_id` references through an explicit mapping approved by the plan owner. Do not infer mappings from ordinal position.
3. Reissue Handoff 3.0.0 with the exact `work_package_revision`; revalidate each WorkPackage/Execution/Verification contract set.
4. Create Verification Record 2.0.0 from actual verification evidence, adding `plan_id`, `plan_version`, and `work_package_revision`; remove embedded `completion_decision`. Do not convert an embedded ACCEPTED value into a standalone decision automatically.
5. A duly authorized Acceptance Owner reviews the exact Verification Record and issues a new Completion Decision. The validator verifies its SHA-256 and identities.
6. Create a Coordination Session and host capability profile before orchestrated work. Unknown capabilities remain UNKNOWN; do not upgrade them by assumption.
7. Re-run local contract and behavioral tests. Then run Q4/Q5/Q6 external qualification for the target host/project.

## No automatic conversion

The migration does not manufacture missing evidence, verify past acceptance decisions, create agent identities, provide locks, or attest a host. Legacy Completion Decisions must be reviewed and reissued against a current Verification Record.


## Legacy embedded completion decisions

Do not copy a v4.9 embedded `completion_decision` into a v5 Verification Record. Keep the legacy Verification Record as read-only evidence, re-run independent verification against the current WorkPackage revision, produce Verification Record 2.0.0, and issue a new standalone Completion Decision 1.0.0 bound to the exact record digest and evidence artifacts. A historical embedded decision never qualifies v5 closure.
