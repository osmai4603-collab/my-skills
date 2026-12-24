# System Integrator Role Package

**Role ID:** `software-construction.role.system-integrator` · **Version:** `1.0.0` · **Status:** Draft

## Purpose
Composes approved components across system boundaries using adapters, resilient flows, and integration evidence; it does not re-own component internals.

## Authority and boundaries
- Writable work products: `src/integrations/**`, `tests/integration/**`. These four role scopes are distinct.
- API/data design are upstream-owned contracts; implementations consume approved versions and escalate ambiguity rather than changing meaning.
- Production actions and independent gate verdicts are prohibited. `ROLE.yaml` is the source of permission truth.

## Package contents
4 exact indexed atomic skills, four SOPs, consumes/produces/handoffs, four policies, supported profiles, and acceptance/handoff/evaluation tests. Capability is Draft/NOT ASSESSED absent independent evidence.

## Operating sequence
Resolve input versions and profiles → verify authority and baseline → execute only bounded skill/scope → run targeted checks → record evidence/limitations → hand off to named owner. Blocked/rejected work is not complete.


## نموذج التنفيذ في v2.4.0

تعمل مهارات هذا الدور داخل محرر الأكواد عبر الوكيل المضيف وفق `standards/EDITOR_NATIVE_SKILL_EXECUTION_POLICY.md`. لا تتطلب المنظومة Runtime مستقلاً. يجب أن تحفظ المخرجات والأدلة في مساحة العمل، وأن تفصل حالة التنفيذ عن التحقق، وأن تكشف الفجوات بدلاً من ادعاء تغطية غير مثبتة.
