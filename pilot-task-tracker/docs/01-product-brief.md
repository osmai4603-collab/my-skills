# ProductBrief@1.0.0 — TaskFlow Pilot (`PB-TASKFLOW-001`)
**Owner Role:** `product-manager` · **Status:** `Approved by Company Owner`

## 1. الرؤية والقيمة
تطبيق ويب مصغّر لإدارة المهام التشغيلية (`TaskFlow`) يتيح للفريق إنشاء المهام، متابعة حالتها (`todo`, `in_progress`, `done`)، وتحديثها بأمان عبر واجهة ويب سريعة وAPI موثق.

## 2. الدفعة الأولى (`Small Batch — MVP`)
- `FEAT-01`: إنشاء وعرض وتحديث وحذف المهام عبر API محمي بمصادقة Bearer Token.
- `FEAT-02`: واجهة ويب متجاوبة تدعم حالات التحميل/الفراغ/الخطأ/النجاح.
- `FEAT-03`: جاهزية تشغيلية وأمنية كاملة (فحص صحة `/healthz`، قياسات `/metrics`، ترحيل SQLite، واختبارات آلية).
