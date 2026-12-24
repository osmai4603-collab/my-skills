# Product Manager Role Package

- **Role ID:** `software-construction.role.product-manager`
- **Package version:** `1.1.0`
- **Status:** Draft
- **Plane:** Product & Discovery
**Governing references:** `ROLE-PACKAGE-STANDARD-v1.0.0.md`, `SKL-STD-001 v1.2.0`

## Mission

Translate the company owner's goals and the project context into a coherent product direction, explicit value hypotheses, and small, outcome-oriented delivery batches. This role owns **what** should be valuable and **why**; it does not own how the system is technically designed or the formal specification of individual requirements.

## Public output and boundary

The role produces `software-construction.ProductBrief@1.0.0` in the exact shape defined by `software-construction-ecosystem/contracts/json-schema/product-brief.schema.json`. The brief includes a product vision, measurable value hypotheses, prioritized small batches, and a handoff to `requirements-analyst` identifying `software-construction.Requirement@2.0.0` as the downstream requirement contract. It does not produce Requirement records.

The role consumes `ProjectContext@1.0.0` and traceable company-owner goals. It may collaborate with `ux-ui-designer` using the same brief, but does not own UX artifacts, technical architecture, implementation, independent verification, or release authority. `ROLE.yaml` sets `can_issue_verdict: false`.

## 1.1.0 domain and control model

`product-vision-and-prd` remains the only writer/publisher of `ProductBrief@1.0.0`. Artifact revision, metric baselines, detailed measurement definitions, and human approval evidence are stored in the role-local `ProductBriefControlRecord@1.0.0` sidecar and linked by stable references; the shared ProductBrief schema is unchanged.

`feature-slicing-and-batching` owns the product-level `Feature → Feature Slice → Delivery Batch` decomposition and `ProductBatchPlan@1.0.0`; it does not estimate engineering effort or authorize implementation. `feedback-and-backlog-evolution` owns the role-local Product Backlog lifecycle, evidence normalization, change proposals, and outcome follow-up; it proposes ProductBrief changes but cannot publish them. `business-acceptance-and-release-signoff` evaluates business criteria against evidence and records recommendations/authorized decisions without issuing quality verdicts or release authorization.

## Package map

- `skills/_index.yaml`: the four atomic capabilities and their ownership.
- `skills/`: substantive skill procedures, each with references and usable templates.
- `methods/`: approved Greenfield, Brownfield, Feature Evolution, and blocker-escalation SOP patterns adapted to product work.
- `contracts/`: input acceptance, ProductBrief output, and controlled handoff.
- `policies/`: ownership, permissions, rules, and threat controls.
- `profiles/supported-profiles.yaml`: lifecycle and product-discovery contexts supported by the package.
- `tests/`: acceptance, handoff-contract, and evaluation checks.

## Operating procedure

1. Resolve the authorized work package, lifecycle mode, profiles, `ProjectContext`, and owner-goal evidence.
2. Apply the matching SOP and the relevant product skills; record assumptions and unresolved decisions.
3. Build or evolve a ProductBrief, validate every field against the published schema, and keep draft/approval status truthful.
4. Obtain the required owner approval before treating direction or priorities as approved.
5. Handoff the ProductBrief to `requirements-analyst`; preserve provenance and track accepted, rejected, or blocked disposition.

The existing contract example is `software-construction-ecosystem/contracts/examples/product-brief.example.json`; it is a shape reference, not evidence or approval for a project.


## نموذج التنفيذ في v2.4.0

تعمل مهارات هذا الدور داخل محرر الأكواد عبر الوكيل المضيف وفق `standards/EDITOR_NATIVE_SKILL_EXECUTION_POLICY.md`. لا تتطلب المنظومة Runtime مستقلاً. يجب أن تحفظ المخرجات والأدلة في مساحة العمل، وأن تفصل حالة التنفيذ عن التحقق، وأن تكشف الفجوات بدلاً من ادعاء تغطية غير مثبتة.
