# Data Architect

**Role ID:** `software-construction.role.data-architect` · **Version:** `1.0.0` · **Status:** Draft  
**Primary archetype:** `Design / Specification` · **Plane:** Architecture  
**Assessment:** NOT ASSESSED; package documentation is not proof of capability.

## Mission and owned outputs

This role owns conceptual, logical, and physical data design; system-of-record boundaries; transaction and consistency rationale; indexing; lifecycle and migration design; classification and privacy constraints. It creates versioned design artifacts and evidence for downstream implementation and independent evaluation.

## Boundaries

Owns data design and persistence constraints, not domain semantics, API payloads, executable schemas, migration code, production operations, or legal compliance determinations.

The role writes only within the `write_scope` in `ROLE.yaml`; it does not implement software or issue QG verdicts. The owning downstream role retains implementation, verification, and production authority.

## Skills and workflow

See [`skills/_index.yaml`](skills/_index.yaml) for the exact skill inventory, unique output ownership, dependencies, and contract inputs. Use the Greenfield, Brownfield, Feature Evolution, and Blocker Escalation SOPs under `methods/`. Each skill includes a focused procedure, decision reference, and output template.

## Contracts, profiles, and evidence

`contracts/consumes.yaml` and `contracts/produces.yaml` define versioned boundaries; `contracts/handoffs.md` defines transfer states and retained evidence. Profiles listed in `profiles/supported-profiles.yaml` are draft candidates only (`not_assessed`) until independently evaluated. Preserve source references, baseline, assumptions, validation method, and limitations with every artifact.

## Validation

Use [`tests/acceptance-tests.md`](tests/acceptance-tests.md), [`tests/handoff-contract-tests.md`](tests/handoff-contract-tests.md), and [`tests/evaluation-rubric.md`](tests/evaluation-rubric.md). The `role-manifest.schema.json` in the ecosystem contracts validates `ROLE.yaml`; no package status or documentation claims imply operational approval.


## نموذج التنفيذ في v2.4.0

تعمل مهارات هذا الدور داخل محرر الأكواد عبر الوكيل المضيف وفق `standards/EDITOR_NATIVE_SKILL_EXECUTION_POLICY.md`. لا تتطلب المنظومة Runtime مستقلاً. يجب أن تحفظ المخرجات والأدلة في مساحة العمل، وأن تفصل حالة التنفيذ عن التحقق، وأن تكشف الفجوات بدلاً من ادعاء تغطية غير مثبتة.
