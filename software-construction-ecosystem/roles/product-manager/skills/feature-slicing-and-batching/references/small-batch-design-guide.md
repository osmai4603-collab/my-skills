# Small-Batch Design Guide

## A useful product slice

A batch should deliver an observable user or business outcome, or produce a deliberate learning result that tests a value hypothesis. Prefer the smallest coherent slice that can be reviewed and measured. A batch is not automatically small because it is labeled MVP, sprint, epic, or feature.

## Slicing heuristics

- Slice by user journey step, capability, policy boundary, or progressively available outcome.
- Make an early slice useful or informative; avoid dependencies that postpone all user value until the final batch.
- State exclusions alongside scope so stakeholders can identify deferred value.
- Connect each batch to a hypothesis and success criterion; distinguish leading signals from target outcomes.
- Sequence by value, uncertainty reduction, risk, dependency, and approved priority.
- Mark uncertain feasibility as a question for technical owners, not a product promise.

## Product and technical boundaries

Product manager owns outcome, priority, and desired release meaning. Engineering owns architecture, implementation decomposition, technical dependency analysis, and estimates. The product manager may record and negotiate consequences but must not substitute for technical owners.

## ProductBrief mapping

Copy only reviewed batch data into `small_batches`: `batch_id`, `title`, `goal`, `hypothesis_ids`, `scope.in_scope`, `scope.out_of_scope`, `success_criteria`, `priority`, and `status`. Keep the shared schema authoritative. Draft plans may use proposed decisions; the published enum distinguishes proposed work from approved/in-progress/completed work.
