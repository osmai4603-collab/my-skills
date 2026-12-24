# Changelog

## 1.2.0 — 2026-12-24

- Editor-native functional capability enhancements and project intelligence upgrades.
- Clarified functional discovery, skill selection, implementation evidence, and end-to-end verification responsibilities.


## 1.1.0 — 2026-12-23

- Clarified single-writer ownership of ProductBrief and added a role-local control record for artifact revision, provenance, measurement detail, and human approval evidence.
- Formalized Feature → Feature Slice → Delivery Batch and typed dependencies without assuming engineering feasibility or estimates.
- Separated Product Backlog from ProductBrief batches; formalized feedback evidence, change proposals, and post-release outcome review ownership.
- Separated business acceptance record/recommendation from authorized human acceptance and external release authorization.
- Added role-local JSON Schemas, semantic validators, positive/negative examples, skill rules catalogs, reference-loading policies, and evaluation plans.
- Normalized the requirements-analyst ProductBrief consumer to the exact shared schema.
- All four skills remain Draft; conformance and behavioral readiness are not certified.

## 1.0.0

- Initial draft package defining product vision, value hypotheses, small-batch planning, backlog evolution, and business acceptance evidence.
- Publishes `software-construction.ProductBrief@1.0.0`; formal requirements remain owned by `requirements-analyst` under `software-construction.Requirement@2.0.0`.
- Establishes the Product Plane boundary: owns what/why, not technical architecture, formal requirement specification, implementation, or independent verdicts.
