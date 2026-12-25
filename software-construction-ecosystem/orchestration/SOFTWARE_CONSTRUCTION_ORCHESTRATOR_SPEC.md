# مواصفة منسق إنشاء البرمجيات

**Skill ID:** `software-construction.software-construction-orchestrator`  
**Version:** `0.2.0`  
**Status:** `Draft — Not Approved`  
**Primary Archetype:** `Orchestration / Workflow`  
**Evaluation:** `NOT ASSESSED`

المدخل التنفيذي هو [`../skills/software-construction-orchestrator/SKILL.md`](../skills/software-construction-orchestrator/SKILL.md). يعمل المنسق داخل محرر الأكواد عبر الوكيل المضيف، ولا يتطلب Runtime مستقلاً.

## المسؤولية

تنسيق دورة إنشاء البرمجيات: اكتشاف طبيعة المشروع وتصنيفه، اشتقاق قدرات الحل ومكوناته ومعمارياته وتقنياته عبر الملاك المختصين، اختيار أقل مجموعة مهارات تغطي الحاجة، التخطيط والتسليم ومتابعة التنفيذ والتحقق والقبول.

## حدود التشغيل

- لا يوجد مشروع Runtime أو خدمة dispatch أو HTTP adapters أو worker pool في v2.4.0.
- لا يفترض المنسق ميزات محددة في VS Code أو Antigravity؛ يستخدم فقط أدوات المضيف المتاحة والمصرح بها.
- تحفظ حالة التقدم في `EditorWorkflowLedger@1.0.0` داخل مساحة العمل.
- التسلسل هو الوضع الافتراضي؛ لا توازٍ دون دعم مثبت وفصل واضح للكتابة والقرارات.
- لا يملك مخرجات المهارات التخصصية ولا يصدر أحكام QG أو قبول المنتج أو موافقات النشر.

## المدخلات والمخرجات

يستهلك الطلب والسلطة وخط الأساس و`ProjectDiscoveryRecord` والمتطلبات والمجال و`SolutionCapabilityMap` وفهارس الأدوار والعقود ومخرجات المهارات ونتائج التحقق والقبول.

ينتج `OrchestrationPlan` و`WorkPackageSet` و`HandoffRegister` و`EditorWorkflowLedger` و`ConstructionCompletionReport` وسجلات الفجوات والحواجز.

## نموذج القدرة الوظيفية

1. L1 — Functional Design Completeness.
2. L2 — Functional Implementation Completeness.
3. L3 — End-to-End Functional Integration & Acceptance.

التعريف ومعايير القبول في `architecture/FUNCTIONAL_CAPABILITY_LEVELS.md`.
