# Quality Engineer

**Role ID:** `software-construction.role.quality-engineer` · **Version:** `1.0.0` · **Status:** Draft  
**Source role:** `quality-engineering`

Quality Engineer owns its discipline's build/design outputs: TestStrategy@1.0.0, AutomatedTestSuite@1.0.0, PerformanceContractEvidence@1.0.0, QualityGateEvidence@1.0.0. The role supplies evidence for `QG-3` only; the independent gate owner retains assessment, findings, exceptions, and verdict authority. No production action is authorized by this package.

## Package map
`ROLE.yaml` defines identity, narrow write scope, approval limits, interactions, and evidence routing. `skills/_index.yaml` enumerates the exact atomic capabilities. `methods/` contains all four operating procedures; `contracts/` defines consumed/produced artifacts and handoff states; `policies/`, `profiles/`, and `tests/` define guardrails, supported contexts, and acceptance/evaluation.

## Use and assurance
Start read-only. Resolve approved profiles and contract versions, capture a baseline, follow the appropriate SOP, run scoped checks, preserve failures and limitations, and hand off with an explicit state. References to NIST SSDF, Google SRE, DORA, SLSA, or OpenTelemetry are practice references only and do not establish certification, compliance attestation, or demonstrated capability. See `tests/acceptance-tests.md` before readiness review.


## نموذج التنفيذ في v2.4.0

تعمل مهارات هذا الدور داخل محرر الأكواد عبر الوكيل المضيف وفق `standards/EDITOR_NATIVE_SKILL_EXECUTION_POLICY.md`. لا تتطلب المنظومة Runtime مستقلاً. يجب أن تحفظ المخرجات والأدلة في مساحة العمل، وأن تفصل حالة التنفيذ عن التحقق، وأن تكشف الفجوات بدلاً من ادعاء تغطية غير مثبتة.

تغطي استراتيجية التحقق مستويات التصميم والتنفيذ والتكامل/القبول مع مصفوفة `FunctionalTraceabilityMatrix@1.0.0`.
