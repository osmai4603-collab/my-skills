# المرحلة P5 — تكامل إرشادات تنسيق Antigravity والتحقق

> [العودة إلى الفهرس الرئيسي](../execution-plan.md) · [`execution-plan.json`](../execution-plan.json) · [`decisions.md`](../decisions.md)

| الحقل | القيمة |
| --- | --- |
| `phase_id` | `P5` |
| `المتطلبات المغطاة` | `REQ-014`, `REQ-015` |
| `الاعتماد على مراحل` | `P4` |
| `الموجات` | `WAVE-006` (`SINGLE`: `P5-01`) · `WAVE-007` (`SINGLE`: `P5-02`) |
| `بوابة الاعتماد` | فحص عدم الإيحاء بوجود Runtime جدولة تلقائي أو عزل غير مضمون |
| `الحالة` | `COMPLETED_PENDING_REVIEW` |

## الهدف
تحديث إرشادات مساحة العمل الأصلية في Google Antigravity (`.agent/rules/` و`.agent/workflows/`) بدلاً من بناء Runtime منفصل، وفرض قواعد الإيقاف الآمن وفصل الحالات السبع ومنع إصدار أحكام `QG` ذاتياً.

## شروط الدخول والخروج
* **شروط الدخول:** اعتماد نموذج `Blueprint` وقواعد `DAG` من `P4`.
* **شروط الخروج:**
  1. تحديث `.agent/rules/multi-step-delivery.md` و`.agent/workflows/multi-step-delivery.md`.
  2. توثيق قواعد الإيقاف والتصعيد العشر وفصل الحالات السبع ومنع إصدار `QG`.

---

## المهام

### `P5-01` — تحديث قواعد وسير عمل Antigravity (`.agent/rules` و`.agent/workflows`)
* **المالك:** `software-construction-orchestrator` · **الحجم:** `M` (`MEDIUM`) · **التوازي:** `SEQUENTIAL_REQUIRED`
* **الموجة:** `WAVE-006` (`SINGLE`)
* **المتطلبات:** `REQ-014`
* **المشكلة:** الإرشادات الحالية في `.agent/` لا تعكس بالكامل دورة الاكتشاف والاختيار الديناميكي و`Blueprint` الجديدة.
* **النطاق المشمول:** ربط القواعد ببروتوكولات `P1–P4` الجديدة والتنصيص الصريح على أنها تعليمات توجيهية وليست `Runtime` جدولة.
* **النطاق المستبعد:** إعادة إنشاء `orchestrator-runtime`.
* **المسارات المملوكة:**
  * `software-construction-ecosystem/.agent/rules/multi-step-delivery.md`
  * `software-construction-ecosystem/.agent/workflows/multi-step-delivery.md`
* **الاعتماديات:** `P4-01` (`INTEGRATION`), `P4-02` (`INTEGRATION`).
* **المخاطر:** `RISK-006`.
* **معايير القبول:**
  * **`AC-014`:** تشير قواعد وسير عمل Antigravity إلى نموذج التصنيف والاختيار الديناميكي وبوابة اعتماد `Blueprint` دون الادعاء بتنفيذ آلي أو عزل مضمون بذاته.

---

### `P5-02` — توثيق وتكامل قواعد الإيقاف والتصعيد وفصل الحالات السبع ومنع `QG` الذاتي
* **المالك:** `software-construction-orchestrator` · **الحجم:** `S` (`HIGH`) · **التوازي:** `PARALLEL_CONDITIONAL` (جدولت في `WAVE-007` المنفصلة لضمان أقصى أمان بعد تعديل `.agent/`).
* **الموجة:** `WAVE-007` (`SINGLE`)
* **المتطلبات:** `REQ-015`
* **المشكلة:** الخلط بين حالة التنفيذ وحالة `QG` أو مواصلة العمل رغم نقص الصلاحية أو القرار يعرّض المشروع لمخاطر جسيمة.
* **النطاق المشمول:** الحالات العشر للإيقاف والتصعيد من §16 وفصل الحالات السبع من §19.
* **النطاق المستبعد:** تغيير منطق بوابات `QG-1..QG-7` المستقلة.
* **المسارات المملوكة:** `software-construction-ecosystem/orchestration/STOP_ESCALATION_AND_STATE_SEPARATION.md`
* **الاعتماديات:** `P4-01` (`CONTRACT`).
* **معايير القبول:**
  * **`AC-015`:** تظهر حالات الإيقاف الـ10 بصيغة تصعيد إلزامية، وتبقى الحالات السبع منفصلة صراحةً دون مساواة `WorkPackage=verified` بحكم `QG`.
