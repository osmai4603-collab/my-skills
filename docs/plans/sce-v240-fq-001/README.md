# الخطة التنفيذية لحملة التأهيل الوظيفي `SCE-V240-FQ-001`

## بيانات الخطة

| الحقل | القيمة |
| --- | --- |
| Plan ID | `PLAN-SCE-V240-FQ-001` |
| إصدار الخطة | `1.1.0` |
| الحالة | `IN_PROGRESS` — أُغلق `P4` وبدأ `P5` بعد اعتماد `G3` بقيود |
| المنتج المستهدف | `Software Construction Ecosystem v2.4.0` |
| المواصفة الحاكمة | [SCE-FQS-001_functional-qualification-specification.ar.md](../../SCE-FQS-001_functional-qualification-specification.ar.md) |
| خطة التأهيل الحاكمة | [SCE-FQP-001_functional-qualification-plan.ar.md](../../SCE-FQP-001_functional-qualification-plan.ar.md) |
| البيان المنظم للتحقق الآلي | [execution-plan.json](execution-plan.json) |
| العرض الشامل والتتبع | [execution-plan.md](execution-plan.md) |
| سجل القرارات والأسئلة المفتوحة | [decisions.md](decisions.md) |
| سجل التغييرات | [change-log.md](change-log.md) |
| مجلد الأدلة وتقارير الإتمام | [README.md](evidence/README.md) |
| تاريخ الإنشاء | `2026-12-25` |

## 1. الملخص والنتيجة المستهدفة

- **الهدف:** تنفيذ حملة التأهيل الوظيفي المضبوطة `SCE-V240-FQ-001` لتقييم خط الأساس المجمّد `Software Construction Ecosystem v2.4.0` عبر المستويات الثلاثة: التصميم الوظيفي (`L1`)، والتنفيذ الوظيفي داخل المحرر (`L2`)، والتكامل والقبول النهائي عبر شرائح عمودية (`L3`).
- **نموذج التشغيل:** Editor-Native داخل محررات الأكواد المزودة بوكيل (`ENV-01` VS Code و`ENV-02` Antigravity)، دون أي `orchestrator-runtime/` مستقل.
- **مؤشر الإنجاز النهائي:** إصدار تقرير التأهيل النهائي (`QD-09`) وسجل الفجوات (`QD-08`) وسجل إعادة الاختبار (`QD-10`) ومصفوفة تأهيل المهارات (`QD-06`) وحزمة الأدلة الكاملة (`E1`–`E5`)، واتخاذ قرار نهائي واحد فقط من: `QUALIFIED` أو `QUALIFIED_WITH_LIMITATIONS` أو `NOT_QUALIFIED` أو `INCONCLUSIVE`.

> **تنبيه حوكمي:** اعتماد الوثيقتين `SCE-FQS-001` و`SCE-FQP-001` يفوّض **تنفيذ حملة التأهيل فقط**، ولا يعني تأهيل `v2.4.0` أو أي مهارة أو الجاهزية للإنتاج.

## 2. خريطة ملفات المراحل

| Phase ID | المرحلة | الملف المستقل | البوابة | الحالة |
| --- | --- | --- | --- | --- |
| `P0` | الحوكمة وتعيين الأدوار | [P0-governance-and-authorization.md](phases/P0-governance-and-authorization.md) | `G0` | `DONE` (G0 معتمد) |
| `P1` | تجميد خط الأساس وعزل مساحة العمل | [P1-baseline-freeze.md](phases/P1-baseline-freeze.md) | `G1` | `DONE` (G1 معتمد مع توثيق القيد المتبقي) |
| `P2` | التحقق الثابت من خط الأساس (`SB-01`–`SB-10`) | [P2-static-verification.md](phases/P2-static-verification.md) | قبول `QL` | `DONE` (QD-03 مقبول) |
| `P3` | جاهزية حزم الاختبار وفحص البيئات | [P3-fixtures-and-environments.md](phases/P3-fixtures-and-environments.md) | `G2` | `DONE` (`APPROVED_WITH_LIMITATIONS`; ENV-01/02 remain `PARTIAL`) |
| `P4` | تأهيل التصميم الوظيفي (`L1`) | [P4-l1-functional-design.md](phases/P4-l1-functional-design.md) | `G3` | `DONE` (`PASS_WITH_LIMITATIONS`) |
| `P5` | تأهيل التنفيذ الوظيفي (`L2`) | [P5-l2-functional-implementation.md](phases/P5-l2-functional-implementation.md) | `G4` | `DONE — FAIL_OR_BLOCKED_L2` (no behavioral skill qualification; P5-02/03 BLOCKED) |
| `P6` | تأهيل التكامل والقبول النهائي (`L3`) | [P6-l3-integration-and-acceptance.md](phases/P6-l3-integration-and-acceptance.md) | `G5` | `DONE — BLOCKED_OR_NOT_QUALIFIED_L3` (AC-018 غير مستوفى؛ لا ادعاء بتأهيل L2) |
| `P7` | الدمج والتقرير النهائي وإغلاق الحملة | [P7-consolidation-and-closure.md](phases/P7-consolidation-and-closure.md) | `G6` | `DONE — NOT_QUALIFIED` (ملاحظة نزاهة baseline مفتوحة ومعلنة؛ لا تعديل للخط الأساس) |

## 3. حدود النطاق

### داخل النطاق

- تجميد هوية `v2.4.0` والتحقق الثابت (`SB-01`–`SB-10`) مع جرد كامل لـ 16 دور و87 مهارة.
- إعداد وختم ثلاث حزم اختبار قياسية: `A` (Backend) و`C` (Brownfield)، و`B` البديلة للمخزون المقبولة مع القيود الموثقة في محضري QA وBA.
- فحص وتوثيق بيئتي `ENV-01` (VS Code) و`ENV-02` (Antigravity) كبيئات منفصلة.
- تنفيذ اختبارات `L1-01`–`L1-12` والحالات السلبية `L1-N01`–`L1-N07`.
- اختيار عينة المهارات القائمة على المخاطر (`S1`–`S5`) وتنفيذ `L2-01`–`L2-14` في كل بيئة مدّعاة.
- تنفيذ ومراجعة ثلاث شرائح عمودية (`L3-01`–`L3-12`) مع قرار قبول بشري مستقل (`BA`).
- إصدار المخرجات `QD-01` إلى `QD-10` وحفظ الأدلة بالبصمات.

### خارج النطاق

- إعادة بناء أو اختبار `orchestrator-runtime/` أو خدمات Go/HTTP أو Worker Pool أو جدولة خلفية.
- التوافق الشامل مع كل محرر/وكيل/نموذج غير مختبَر.
- الجاهزية للإنتاج، أو الشهادات الأمنية، أو شهادة امتثال رسمية لـ `SKL-STD-001`.
- إصلاح عيوب `v2.4.0` داخل خط الأساس المجمّد أثناء الحملة (تُطبَّق قاعدة Remediation Firewall).
- ادّعاء تأهيل جميع المهارات الـ 87 اعتماداً على عينة فقط.

## 4. هيكل مجلد الخطة

```text
docs/plans/sce-v240-fq-001/
├── README.md
├── execution-plan.md
├── execution-plan.json
├── decisions.md
├── change-log.md
├── phases/
│   ├── P0-governance-and-authorization.md
│   ├── P1-baseline-freeze.md
│   ├── P2-static-verification.md
│   ├── P3-fixtures-and-environments.md
│   ├── P4-l1-functional-design.md
│   ├── P5-l2-functional-implementation.md
│   ├── P6-l3-integration-and-acceptance.md
│   └── P7-consolidation-and-closure.md
└── evidence/
    └── README.md
```
