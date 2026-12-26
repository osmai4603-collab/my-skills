# إشعار أرشفة الخطة

| الحقل | القيمة |
| --- | --- |
| حالة الأرشفة | `ARCHIVED_BY_OWNER_REQUEST` |
| تاريخ الأرشفة | `2026-12-27` |
| الحالة المسجلة قبل الأرشفة | `IN_PROGRESS` (السجل الأصلي) / `DONE — NOT_QUALIFIED` (حالة تنفيذ P7/G6 كما سُجلت داخل الخطة) |
| الموقع السابق | `docs/plans/sce-v240-fq-001/` |
| الحالة عند الأرشفة | حملة تأهيل وظيفي مغلقة بتقرير نهائي `NOT_QUALIFIED` مع ملاحظة نزاهة baseline مفتوحة ومعلنة |

أُرشف هذا المجلد بطلب المالك لأرشفة خطة `SCE-V240-FQ-001` والوثيقتين الحاكمتين المرتبطتين بها. لم تُحذف ملفات أو أدلة؛ نُقلت المواد كما هي إلى الأرشيف، وصُححت روابط الفهرس ومسارا الوثيقتين الحاكمتين داخل `README.md` فقط لملاءمة الموقع الجديد.

**تعارض/ملاحظة حالة موثقة:** يذكر فهرس الخطط النشط السابق أن الحالة `BASELINED`، بينما يسجل سجل الخطة نفسه (`README.md` / `execution-plan.json` / `decisions.md` / `change-log.md`) أن P7/G6 أُغلقت بحكم `NOT_QUALIFIED` مع ملاحظة نزاهة baseline مفتوحة (`roles/product-manager/contracts/produces.yaml` مختلف عن manifest والأرشيف؛ 1,962/1,963 مطابق). الأرشفة هنا إدارية ولا تغيّر هذا الحكم ولا تعني تأهيل `v2.4.0` أو أي مهارة.

**قيود غير محلولة بقيت مسجلة:**
- لم يُعدّل خط الأساس المجمّد؛ وملف `produces.yaml` المذكور بقي ملاحظة نزاهة مفتوحة بلا سبب/توقيت مؤكد (`UNKNOWN / NOT_AVAILABLE`).
- لا تأهيل سلوكي للمهارات: فجوة الاستدعاء الأصلي للمهارات بقيت مسجلة، ونتائج L2/L3 لم تصل إلى أدلة شريحة كاملة قابلة للقبول.
- لا توجد خطة بديلة معتمدة أو قرار إعادة اختبار/معالجة معتمد ضمن هذا الإجراء.

**المواد الحاكمة المؤرشفة مع الخطة:**
- [SCE-FQP-001_functional-qualification-plan.ar.md](../../SCE-FQP-001_functional-qualification-plan.ar.md)
- [SCE-FQS-001_functional-qualification-specification.ar.md](../../SCE-FQS-001_functional-qualification-specification.ar.md)

**مراجع داخل الخطة:**
- [README.md](./README.md)
- [execution-plan.md](./execution-plan.md)
- [execution-plan.json](./execution-plan.json)
- [decisions.md](./decisions.md)
- [change-log.md](./change-log.md)
- [evidence/](./evidence/)

راجع أيضاً [فهرس أرشيف الخطط](../README.md) و[تقرير الأرشفة والفروقات السابق](../ARCHIVE-REVIEW-2026-12-24.md).
