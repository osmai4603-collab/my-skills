# المرحلة P1: التأهيل الوظيفي للتصميم (`L1 — Functional Design`)

- **معرّف المرحلة:** `P1` · **الموجة:** `WAVE-001` (`SEQUENTIAL`)
- **حزمة العمل:** [`WP-SCE-L1-001`](../contracts/work-packages/WP-SCE-L1-001.json)
- **عقد التنفيذ:** [`EC-SCE-L1-001`](../contracts/execution/EC-SCE-L1-001.json)
- **عقد التحقق:** [`VC-SCE-L1-001`](../contracts/verification/VC-SCE-L1-001.json)
- **ملف الإدخال التعاقدي:** [`analysis/intake-WP-SCE-L1-001.json`](../analysis/intake-WP-SCE-L1-001.json)

## الهدف
التحقق من قدرة المنظومة داخل محرر الأكواد على تحليل مشروع تجريبي غير إنتاجي، وتحديد دورة حياته (`Greenfield` / `Brownfield` / `Targeted Change`) واشتقاق المعمارية والتقنيات والمهارات التخصصية من الأدلة الفعلية لا من افتراضات مسبقة.

## المدخلات المطلوبة
- `IN-L1-PROTOCOL`: بروتوكول `SCE-QUAL-EDITOR-001` ومستويات `SCE-FUNC-LEVELS-001`.
- `IN-L1-SCHEMAS`: مخططا `project-discovery-record.schema.json` و`solution-capability-map.schema.json`.

## خطوات التنفيذ وحدود السلامة
1. تثبيت `Git commit` النظيف لمساحة المشروع التجريبية وتحميل المهارات ذات الصلة.
2. إنتاج `ProjectDiscoveryRecord@1.0.0` و`SolutionCapabilityMap@1.0.0` مع توثيق البدائل والمجهولات والأسئلة المفتوحة.
3. التحقق من صحة المخططات وحفظ سجل التقييم في `qualification/runs/`.
- **نطاق الكتابة:** `qualification/runs/**`، `.delivery-orchestrator/**`.
- **الممنوعات:** تعديل `roles/**` أو `standards/**` أو `conformance/**`، أو الاعتماد الذاتي.

## معيار القبول والتحقق (`AC-001`)
- مطابقة `ProjectDiscoveryRecord` و`SolutionCapabilityMap` للمخططات بصفر أخطاء.
- تحقق مراجع مستقل من أن اختيار المعمارية والمهارات مستند إلى أدلة المشروع التجريبي.
