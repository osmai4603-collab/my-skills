# Changelog

## 0.2.0 — 2026-12-24

- استبدال نموذج Runtime مستقل بنموذج تنسيق Editor-Native قابل للتطبيق داخل محررات الأكواد.
- إضافة `EditorWorkflowLedger@1.0.0` لحفظ الحالة والتقدم والأدلة داخل مساحة العمل.
- إضافة مستويات القدرة الوظيفية الثلاثة: التصميم، التنفيذ، والتكامل/القبول.
- جعل اكتشاف طبيعة المشروع واشتقاق المكونات والمعمارية والتقنيات قبل اختيار المهارات جزءاً من المسار الأساسي.
- تعزيز كشف فجوات التخصصات ومنع إسنادها بصمت إلى مهارة عامة.
- إضافة التحقق من التتبع الوظيفي والتدفقات العمودية وقبول صاحب العمل.
- لا يتضمن الإصدار Runtime مستقلاً ولا يدعي تنسيقاً خلفياً أو تلقائياً.

## 0.1.0 — 2026-12-20

- Initial Orchestration / Workflow skill package.
- Formalized skill selection, dependency graph, scheduling, WorkPackage and Handoff lifecycle.
- Added orchestration-specific `OrchestrationPlan`, `WorkflowRun`, and `SkillRegistryEntry` contracts.
- Preserved specialist artifact ownership and independent QG verdict ownership.
- Added permission, recovery, evidence, acceptance and evaluation policies.
