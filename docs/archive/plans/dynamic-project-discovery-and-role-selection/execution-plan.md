# خطة تنفيذ مواصفة اكتشاف المشروع والاختيار الديناميكي للأدوار والمعماريات والتقنيات

| الحقل | القيمة |
| --- | --- |
| `plan_id` | `PLAN-SCE-DYNAMIC-DISCOVERY-001` |
| `plan_version` | `1.0.0` |
| `schema_version` | `1.0.0` |
| `handoff_schema_version` | `2.0.0` |
| `status` | `BASELINED` |
| `تاريخ الإنشاء` | `2026-12-24` |
| `البيان المنظم (مصدر الحقيقة الآلي)` | [`execution-plan.json`](execution-plan.json) |
| `المواصفة المستهدفة` | `SCE-ARCH-PROPOSAL-002 v1.0.0` (مواءمةً مع `software-construction-ecosystem v2.4.0`) |
| `ملفات القرارات والتغيير` | [`decisions.md`](decisions.md) · [`change-log.md`](change-log.md) |

> **تنبيه الحالة:** الخطة في حالة **`BASELINED`** وجميع المهام الـ15 نفذت ولم تبق أي مهمة غير منفذة. جميع الأسئلة المفتوحة (`OPEN-001` إلى `OPEN-005`) حُسمت بموافقة المستخدم وسُجلت كقرارات `APPROVED` (`DEC-003`..`DEC-007`) في [`decisions.md`](decisions.md). مهمة P6-02 اكتملت تقنيًا وبحزمة الأدلة، بينما المراجعة المستقلة واعتماد الإنتاج والتأهيل الإضافي ما زالا خارج نطاق التنفيذ الذاتي. هذه الخطة مبنية على **الواقع الفعلي لـ `v2.4.0`** (إزالة `orchestrator-runtime/` واعتماد إرشادات Google Antigravity وإطار `conformance/`).

---

## 1. الملخص والهدف

تحويل المواصفة المقترحة `SCE-ARCH-PROPOSAL-002` من وثيقة مفاهيمية مبنية على `v2.2.0` إلى قدرات حوكمة ومواصفات وقوالب وإرشادات تشغيلية داخل `software-construction-ecosystem v2.4.0`، تُمكّن المنظومة من:
1. اكتشاف المشروع وتصنيفه وفق **12 محوراً** وفصل الحقائق عن الافتراضات والمجهولات.
2. اختيار **أقل مجموعة أدوار كافية ديناميكياً** مع ربط أهلية المهارات بإطار `conformance/`.
3. توجيه قرارات المعمارية واختيار التقنيات حصراً إلى `solution-architect` بالأدلة والبوابات الأربع.
4. إصدار وثيقة `PROJECT_EXECUTION_BLUEPRINT.md` للموافقة البشرية قبل أي تنفيذ فعلي، مع دعم مسار مختصر للطلبات الصغيرة وآلية تغيير خفيف.
5. دمج المسار في إرشادات Antigravity (`.agent/rules/` و`.agent/workflows/`) وإثبات تغيّر الاختيارات عبر **8 سيناريوهات تجريبية (Pilots)**.

**خارج النطاق الصريح:** بناء محرك جدولة/Runtime منفصل (مثل Go Runtime المحذوف)، أو ترقية حالة المهارات الـ87 من `NOT_ASSESSED` ذاتياً، أو إصدار أحكام بوابات الجودة `QG-1..QG-7`.

---

## 2. خريطة ملفات الخطة (مقسمة حسب المراحل)

| المرحلة | الملف | الهدف الرئيسي | المهام | الاعتماد على مراحل |
| --- | --- | --- | --- | --- |
| `P0` | [`phases/P0-gap-analysis.md`](phases/P0-gap-analysis.md) | تحليل الفجوات ومواءمة `v2.4.0` والعقود | `P0-01`, `P0-02` | — |
| `P1` | [`phases/P1-project-discovery.md`](phases/P1-project-discovery.md) | اكتشاف المشروع وتصنيفه ومسار `Brownfield` | `P1-01`, `P1-02`, `P1-03` | `P0` |
| `P2` | [`phases/P2-dynamic-selection.md`](phases/P2-dynamic-selection.md) | الاختيار الديناميكي للأدوار وبوابة أهلية المهارات | `P2-01`, `P2-02` | `P0`, `P1` |
| `P3` | [`phases/P3-architecture-and-technology-flow.md`](phases/P3-architecture-and-technology-flow.md) | مسار قرارات المعمارية وبوابات اختيار التقنيات | `P3-01`, `P3-02` | `P1`, `P2` |
| `P4` | [`phases/P4-execution-blueprint.md`](phases/P4-execution-blueprint.md) | قالب `PROJECT_EXECUTION_BLUEPRINT.md` وقواعد `DAG` | `P4-01`, `P4-02` | `P2`, `P3` |
| `P5` | [`phases/P5-antigravity-workflow-integration.md`](phases/P5-antigravity-workflow-integration.md) | تحديث إرشادات Antigravity وقواعد الإيقاف وفصل الحالات | `P5-01`, `P5-02` | `P4` |
| `P6` | [`phases/P6-independent-qualification.md`](phases/P6-independent-qualification.md) | سيناريوهات `Pilots` الثمانية والتحقق والتأهيل المستقل | `P6-01`, `P6-02` | `P5` |

---

## 3. سجل المصادر (`SRC-###`)

| المعرف | النوع | المرجع | الإصدار/التاريخ | حالة المراجعة | قيود/ملاحظات |
| --- | --- | --- | --- | --- | --- |
| `SRC-001` | `USER_REQUEST` | `SCE-ARCH-PROPOSAL-002` (مقدمة في المحادثة) | `1.0.0 / 2026-12-23` | `REVIEWED` | مبنية على `v2.2.0` وتشير إلى `orchestrator-runtime` المحذوف |
| `SRC-002` | `CODE` | `software-construction-ecosystem/README.md` | `2.4.0 / 2026-12-24` | `REVIEWED` | جميع المهارات الـ87 في `conformance/` حالتها `NOT_ASSESSED` |
| `SRC-003` | `SPECIFICATION` | `software-construction-ecosystem/orchestration/SOFTWARE_CONSTRUCTION_ORCHESTRATOR_SPEC.md` | `0.1.0` | `REVIEWED` | `Draft — Not Approved` |
| `SRC-004` | `SPECIFICATION` | `software-construction-ecosystem/roles/solution-architect/ROLE.yaml` | `1.0.0` | `REVIEWED` | `Draft` |
| `SRC-005` | `SPECIFICATION` | `software-construction-ecosystem/roles/solution-architect/skills/technology-selection-and-architecture-governance/SKILL.md` | `1.0.0` | `REVIEWED` | `Draft — NOT ASSESSED` |
| `SRC-006` | `USER_REQUEST` | طلب المستخدم لبناء خطة مقسمة حسب المراحل في `docs/plans/` | `2026-12-24` | `REVIEWED` | — |

---

## 4. مصفوفة تتبع المتطلبات (`REQ-###` → `Task` → `AC-###`)

| المتطلب | النوع | الأولوية | المصادر | المهمة | معيار القبول |
| --- | --- | --- | --- | --- | --- |
| `REQ-001` | `COMPATIBILITY` | `MUST` | `SRC-001, SRC-002, SRC-003` | `P0-01` | `AC-001` |
| `REQ-002` | `DATA` | `MUST` | `SRC-001, SRC-002` | `P0-02` | `AC-002` |
| `REQ-003` | `FUNCTIONAL` | `MUST` | `SRC-001, SRC-003` | `P1-01` | `AC-003` |
| `REQ-004` | `FUNCTIONAL` | `MUST` | `SRC-001` | `P1-01` | `AC-004` |
| `REQ-005` | `BUSINESS_RULE` | `MUST` | `SRC-001` | `P1-02` | `AC-005` |
| `REQ-006` | `FUNCTIONAL` | `MUST` | `SRC-001, SRC-002` | `P1-03` | `AC-006` |
| `REQ-007` | `FUNCTIONAL` | `MUST` | `SRC-001, SRC-003` | `P2-01` | `AC-007` |
| `REQ-008` | `SECURITY` | `MUST` | `SRC-001, SRC-002, SRC-004` | `P2-02` | `AC-008` |
| `REQ-009` | `BUSINESS_RULE` | `MUST` | `SRC-001, SRC-004` | `P3-01` | `AC-009` |
| `REQ-010` | `FUNCTIONAL` | `MUST` | `SRC-001, SRC-005` | `P3-02` | `AC-010` |
| `REQ-011` | `DOCUMENTATION` | `MUST` | `SRC-001` | `P4-01` | `AC-011` |
| `REQ-012` | `INTEGRATION` | `MUST` | `SRC-001, SRC-003` | `P4-02` | `AC-012` |
| `REQ-013` | `SECURITY` | `MUST` | `SRC-001` | `P4-01` | `AC-013` |
| `REQ-014` | `OPERABILITY` | `MUST` | `SRC-002, SRC-003` | `P5-01` | `AC-014` |
| `REQ-015` | `BUSINESS_RULE` | `MUST` | `SRC-001, SRC-003` | `P5-02` | `AC-015` |
| `REQ-016` | `QUALITY` | `MUST` | `SRC-001` | `P6-01` | `AC-016` |
| `REQ-017` | `QUALITY` | `MUST` | `SRC-001, SRC-002` | `P6-02` | `AC-017` |
| `REQ-018` | `DOCUMENTATION` | `MUST` | `SRC-006` | `P0-01` | `AC-018` |

> **التغطية:** 18/18 من متطلبات `IN_SCOPE` مرتبطة بمهام ومعايير قبول. جميع القرارات المفتوحة حُسمت في [`decisions.md`](decisions.md).

---

## 5. رسم الاعتماديات وموجات التنفيذ (`WAVE-###`)

```mermaid
flowchart LR
    subgraph W1["WAVE-001 (PARALLEL)"]
        P001["P0-01: مواءمة v2.4.0"]
        P002["P0-02: فجوات العقود"]
    end
    subgraph W2["WAVE-002 (PARALLEL)"]
        P101["P1-01: الاستقبال والتصنيف"]
        P102["P1-02: تصنيف الأدلة"]
        P103["P1-03: مسار Brownfield"]
    end
    subgraph W3["WAVE-003 (PARALLEL)"]
        P201["P2-01: اختيار الأدوار"]
        P202["P2-02: أهلية المهارات"]
    end
    subgraph W4["WAVE-004 (PARALLEL)"]
        P301["P3-01: توجيه المعمارية"]
        P302["P3-02: بوابات التقنيات"]
    end
    subgraph W5["WAVE-005 (PARALLEL)"]
        P401["P4-01: قالب Blueprint"]
        P402["P4-02: قواعد DAG"]
    end
    W6["WAVE-006: P5-01 (.agent/)"]
    W7["WAVE-007: P5-02 (الإيقاف والحالات)"]
    W8["WAVE-008: P6-01 (Pilots الثمانية)"]
    W9["WAVE-009: P6-02 (test_runner & Handoff)"]

    P001 --> P101 & P102 & P103 & P202
    P002 --> P101 & P202
    P101 --> P201
    P102 --> P301 & P302
    P201 --> P301 & P402
    P202 --> P302
    P301 & P302 --> P401
    P401 & P402 --> W6
    P401 --> W7
    W6 & W7 --> W8 --> W9
```

| الموجة | الوضع | المهام | التزامن الأقصى | مالك التكامل |
| --- | --- | --- | --- | --- |
| `WAVE-001` | `PARALLEL` | `P0-01`, `P0-02` | 2 | `software-construction-orchestrator` |
| `WAVE-002` | `PARALLEL` | `P1-01`, `P1-02`, `P1-03` | 3 | `software-construction-orchestrator` |
| `WAVE-003` | `PARALLEL` | `P2-01`, `P2-02` | 2 | `software-construction-orchestrator` |
| `WAVE-004` | `PARALLEL` | `P3-01`, `P3-02` | 2 | `solution-architect` |
| `WAVE-005` | `PARALLEL` | `P4-01`, `P4-02` | 2 | `software-construction-orchestrator` |
| `WAVE-006` | `SINGLE` | `P5-01` | 1 | `software-construction-orchestrator` |
| `WAVE-007` | `SINGLE` | `P5-02` | 1 | `software-construction-orchestrator` |
| `WAVE-008` | `SINGLE` | `P6-01` | 1 | `quality-engineer` |
| `WAVE-009` | `SINGLE` | `P6-02` | 1 | `quality-engineer` |

---

## 6. بوابات جاهزية التخطيط (`PG0–PG8`)

| البوابة | الحالة | الدليل / الملاحظة |
| --- | --- | --- |
| `PG0 — Source Sufficiency` | `PASS` | `SRC-001`..`SRC-006` موثقة بحالة `REVIEWED` |
| `PG1 — Requirement Integrity` | `PASS` | 18 متطلباً ذرياً موثقة دون إسقاط |
| `PG2 — Current-State & Gap` | `PASS` | تم التحقق من `v2.4.0` وتوثيق الفجوة مع `v2.2.0` |
| `PG3 — Work Decomposition` | `PASS` | 7 مراحل و15 مهمة مبررة ومرتبطة بمتطلبات |
| `PG4 — Dependency Integrity` | `PASS` | تم التحقق عبر `validate_plan.py` (0 أخطاء، 0 تحذيرات) |
| `PG5 — Parallelism Assessment` | `PASS` | فُحصت المجالات السبعة لكل موجة توازي (`WAVE-001..WAVE-005`) |
| `PG6 — Acceptance Traceability` | `PASS` | 18 معيار قبول (`AC-001..AC-018`) مرتبطة بطرق تحقق وأدلة |
| `PG7 — Risk & Feasibility` | `PASS` | 7 مخاطر (`RISK-001..RISK-007`) بخطط تخفيف معلنة |
| `PG8 — Baseline Integrity` | `PASS` | جميع الأسئلة المفتوحة حُسمت (`DEC-003..DEC-007`)، الخط الأساس معتمد `BASELINED` وموثق في `CR-002` |
