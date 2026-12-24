# المرحلة P0 — تحليل الفجوات ومواءمة `v2.4.0`

> [العودة إلى الفهرس الرئيسي](../execution-plan.md) · [`execution-plan.json`](../execution-plan.json) · [`decisions.md`](../decisions.md)

| الحقل | القيمة |
| --- | --- |
| `phase_id` | `P0` |
| `المتطلبات المغطاة` | `REQ-001`, `REQ-002`, `REQ-018` |
| `الاعتماد على مراحل` | لا يوجد (المرحلة التأسيسية) |
| `الموجة` | `WAVE-001` (`PARALLEL`، حد التزامن 2) |
| `بوابة الاعتماد` | `PG2` — مراجعة مالك المعمارية لفجوات `v2.4.0` والعقود |
| `الحالة` | `COMPLETED_PENDING_REVIEW` |

## الهدف
تثبيت الفجوات بين المواصفة المقترحة `SCE-ARCH-PROPOSAL-002` (المكتوبة على `v2.2.0`) وواقع المستودع الحالي `v2.4.0`، ومراجعة العقود القائمة قبل تصميم أو إنشاء أي عقود جديدة.

## شروط الدخول والخروج
* **شروط الدخول:** توفر نص `SCE-ARCH-PROPOSAL-002` والوصول إلى مجلد `software-construction-ecosystem/`.
* **شروط الخروج:**
  1. توثيق مصفوفة مواءمة `v2.4.0` وإزالة المراجع التشغيلية القديمة إلى `orchestrator-runtime/`.
  2. صدور مصفوفة فجوات العقود مع توصيات إعادة الاستخدام والتوسيع.

---

## المهام

### `P0-01` — تحديث `SCE-ARCH-PROPOSAL-002` ومواءمتها مع `v2.4.0`
* **المالك:** `software-construction-orchestrator` · **الحجم:** `S` (`HIGH`) · **التوازي:** `PARALLEL_CANDIDATE`
* **المتطلبات:** `REQ-001`, `REQ-018`
* **المشكلة:** النسخة المقترحة تشير إلى `v2.2.0` وإلى `orchestrator-runtime` المحذوف في `v2.4.0` وتغفل إطار `conformance/` ومهارة `brownfield-discovery-and-debt`.
* **النطاق المشمول:** تحديث المراجع الداخلية لتطابق `v2.4.0`، استبدال `orchestrator-runtime` بإرشادات Antigravity، ربط `conformance/` و`brownfield-discovery-and-debt`، وتنظيم الخطة في مجلد مستقل.
* **النطاق المستبعد:** تعديل ملفات المهارات التنفيذية أو تغيير حالة أي مهارة من `NOT_ASSESSED`.
* **المسارات المملوكة:**
  * `docs/plans/dynamic-project-discovery-and-role-selection/**`
  * `software-construction-ecosystem/docs/architecture/SCE_ARCH_PROPOSAL_002_V2.4_ALIGNMENT.md`
* **الاعتماديات:** لا يوجد.
* **المخاطر:** `RISK-001`.
* **معايير القبول:**
  * **`AC-001`:** لا توجد إشارة تشغيلية غير مصنفة إلى `orchestrator-runtime` كعنصر قائم، وتُذكر طبقات `v2.4.0` (`conformance/`، Antigravity، `brownfield-discovery-and-debt`) بدقة.
  * **`AC-018`:** توجد جميع ملفات الخطة في مجلد `docs/plans/dynamic-project-discovery-and-role-selection/` مع ملف مستقل لكل مرحلة من `P0` إلى `P6`.

---

### `P0-02` — تحليل فجوات العقود المشتركة (Contract Gap Analysis)
* **المالك:** `solution-architect` · **الحجم:** `M` (`MEDIUM`) · **التوازي:** `PARALLEL_CANDIDATE`
* **المتطلبات:** `REQ-002`
* **المشكلة:** تقترح المواصفة أسماء سجلات جديدة (مثل `ProjectClassificationRecord` و`RoleSelectionDecision`) دون التحقق من كفاية العقود الموجودة في `contracts/`.
* **النطاق المشمول:** فحص `CONTRACTS_OVERVIEW.md` ومخططات `contracts/json-schema/` ومطابقة الحقول المطلوبة في §18 من المواصفة.
* **النطاق المستبعد:** كتابة مخططات JSON Schema جديدة قبل حسم القرارات المفتوحة (`OPEN-002`, `OPEN-005`).
* **المسارات المملوكة:**
  * `software-construction-ecosystem/docs/architecture/CONTRACT_GAP_MATRIX.md`
* **الاعتماديات:** لا يوجد.
* **المخاطر:** `RISK-002`.
* **معايير القبول:**
  * **`AC-002`:** لكل سجل مقترح في §18 قرار مصنّف صراحةً إلى (`REUSE` / `EXTEND` / `NEW_CONTRACT_PROPOSED`) مع مرجع العقد الحالي والمالك والمستهلكين.
