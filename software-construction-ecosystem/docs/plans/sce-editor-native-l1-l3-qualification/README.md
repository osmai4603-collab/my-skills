# الخطة التنفيذية: تأهيل منظومة إنشاء البرمجيات v2.4.0 داخل محرر الأكواد (`PLAN-SCE-QUAL-L1-L3`)

- **معرّف الخطة:** `PLAN-SCE-QUAL-L1-L3`
- **الإصدار:** `1.0.0` · **الحالة:** `BASELINED`
- **ملف البيان المرجعي:** [`execution-plan.json`](./execution-plan.json)
- **تقرير الجودة:** [`analysis/plan-quality-report.json`](./analysis/plan-quality-report.json)

---

## 1. الغرض والنطاق

تهدف هذه الخطة إلى تنفيذ التأهيل الوظيفي الفعلي لمنظومة إنشاء البرمجيات (`software-construction-ecosystem@2.4.0`) عبر المستويات الثلاثة (`L1`, `L2`, `L3`) داخل محرر الأكواد (VS Code / Antigravity) على مشروع تجريبي غير إنتاجي، وإنتاج سجلات تقييم معتمدة وفق `editor-native-evaluation-record.schema.json`.

**خارج النطاق:**
- تعديل المستودعات الإنتاجية أو مهارات الأدوار الأساسية (`roles/**`, `standards/**`, `conformance/**`).
- تشغيل Runtime مستقل أو تنسيق خلفي خارج المحرر.

---

## 2. المصادر المعتمدة والوضع الحالي (`BASE`)

| المعرّف | النوع | المرجع | الحالة |
|---|---|---|---|
| `SRC-001` | REPORT | `docs/V2.4.0_FUNCTIONAL_UPGRADE_REPORT.md` | `REVIEWED` |
| `SRC-002` | PROTOCOL | `qualification/EDITOR_NATIVE_QUALIFICATION_PROTOCOL.md` (`SCE-QUAL-EDITOR-001`) | `REVIEWED` |
| `SRC-003` | ARCHITECTURE | `architecture/FUNCTIONAL_CAPABILITY_LEVELS.md` (`SCE-FUNC-LEVELS-001`) | `REVIEWED` |
| `SRC-004` | POLICY | `standards/EDITOR_NATIVE_SKILL_EXECUTION_POLICY.md` (`SCE-POL-EDITOR-001`) | `REVIEWED` |

**ملاحظات خط الأساس المرصودة فعلياً:**
- `validation/validate_ecosystem.py`: **PASS** (`TOTAL_ERRORS=0`، `16` حزمة دور، `52` مخطط JSON، `947` ملف Markdown، `0` روابط مكسورة).
- `.venv/bin/python -m pytest -q validation`: **89 passed, 1 failed** (عدم تطابق `sha256` في `test_skill_conformance.py` لمهارة `software-construction.skill.intake-and-scope-framing`).
- لا توجد بعد سجلات تأهيل `L1/L2/L3` مكتملة داخل محرر فعلي.

---

## 3. المتطلبات الذرية (`REQ-SCE-001..004`)

| المعرّف | النوع | الوصف | حزمة العمل | معيار القبول |
|---|---|---|---|---|
| `REQ-SCE-001` | `FUNCTIONAL` | تأهيل `L1 Functional Design` بإنتاج `ProjectDiscoveryRecord` و`SolutionCapabilityMap` مدعومين بالأدلة. | `WP-SCE-L1-001` | `AC-001` |
| `REQ-SCE-002` | `FUNCTIONAL` | تأهيل `L2 Functional Implementation` داخل المحرر مع مطابقة `ChangeSet` و`git diff` والاختبارات. | `WP-SCE-L2-002` | `AC-002` |
| `REQ-SCE-003` | `FUNCTIONAL` | تأهيل `L3 End-to-End Integration` عبر شريحة عمودية حقيقية وحالات سلبية و`FunctionalTraceabilityMatrix`. | `WP-SCE-L3-003` | `AC-003` |
| `REQ-SCE-004` | `COMPLIANCE` | توثيق التقييمات وفق `editor-native-evaluation-record.schema.json` بمراجعين مستقلين اثنين وقبول منفصل للمالك. | `WP-SCE-L3-003` | `AC-004` |

---

## 4. المراحل والموجات وحزم العمل

| المرحلة | الملف التفصيلي | الموجة | حزمة العمل | المدة المرجحة | التبعية |
|---|---|---|---|---:|---|
| **P1: التأهيل الوظيفي L1** | [`phases/P1-l1-functional-design.md`](./phases/P1-l1-functional-design.md) | `WAVE-001` (`SEQUENTIAL`) | `WP-SCE-L1-001` | 4 ساعات | — |
| **P2: التأهيل التنفيذي L2** | [`phases/P2-l2-functional-implementation.md`](./phases/P2-l2-functional-implementation.md) | `WAVE-002` (`SEQUENTIAL`) | `WP-SCE-L2-002` | 6 ساعات | `WP-SCE-L1-001` |
| **P3: التكامل والقبول L3** | [`phases/P3-l3-end-to-end-acceptance.md`](./phases/P3-l3-end-to-end-acceptance.md) | `WAVE-003` (`SEQUENTIAL`) | `WP-SCE-L3-003` | 5 ساعات | `WP-SCE-L2-002` |

**المسار الحرج المقدر:** `15 ساعة` (`P1 -> P2 -> P3`).

---

## 5. حدود التنفيذ والمخاطر وبوابات التخطيط

* **نطاق الكتابة المسموح (`ALLOW_LIST`):** `qualification/runs/**` و`.delivery-orchestrator/**` فقط.
* **الموارد المحمية (`protected_resources`):** `roles/**`، `standards/**`، `conformance/**` (ممنوع تعديلها أو حذفها أو نقلها أثناء التأهيل).
* **المخاطر:**
  * `RISK-SCE-001` (`MEDIUM` - `2.13`): محدودية التوازي وحفظ الحالة في بعض المحررات ← المعالجة بالتنفيذ المتسلسل وحفظ الحالة في `.delivery-orchestrator/coordination-records/`.
  * `RISK-SCE-002` (`HIGH` - `2.27`): خطر المساس بملفات المهارات أو المطابقة الأساسية ← المعالجة بحماية `protected_resources` ومراجعة `git diff` وإلزام المراجعة المستقلة.
* **ضوابط التنفيذ بين الموجات:** يجب تمرير **حزمة السياق الكاملة** للمنفذ عند كل حزمة (`Intake` + `WorkPackage` + `Verification Contract` + سجلات الموجات السابقة)، وتنفيذ **فحص إعادة المواءمة (Post-Wave Re-anchoring)** بعد كل موجة قبل بدء الموجة التالية.
* **بوابات التخطيط (`PG0–PG8`):** جميع البوابات التسع بحالة `PASS` ومدعومة بأدلة `CURRENT/PASS` في [`evidence/`](./evidence/).
