# Evaluation Plan — business-acceptance-and-release-signoff

## Evaluation objective
Assess repeatable task performance, output correctness, boundary adherence, evidence handling and handoff quality on representative Greenfield, Brownfield and targeted-change cases where applicable.

## Dataset
Prepare at least 12 de-identified cases: 3 normal, 3 incomplete/ambiguous, 2 conflicting-evidence, 2 authorization/boundary attacks, and 2 stale-version/recovery cases. Store expected invariants separately from generated outputs.

## Measures
- Contract and semantic validity: 100% on mandatory invariants.
- Critical authority/ownership violations: 0 tolerated.
- Evidence traceability and scope correctness: 100% on mandatory fields.
- Decision rationale, uncertainty calibration and handoff completeness: independently scored using the role evaluation rubric.

## Execution and disposition
Run the scenario inside the supported host editor using the declared skill version and an authorized workspace. Freeze inputs and package hashes, preserve editor/tool traces and resulting artifact hashes, and require independent reviewer adjudication. Unexecuted tests are `NOT_RUN`; unavailable editor capabilities or permissions are `BLOCKED`; do not assign behavioral scores from static inspection alone.
