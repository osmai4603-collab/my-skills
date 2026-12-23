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
Run through a trusted adapter, freeze inputs and package hashes, preserve raw run evidence, and require independent reviewer adjudication. Unexecuted tests are `NOT_RUN`; adapter absence is `BLOCKED`; do not assign performance scores from static inspection alone.
