# Execution Plan Engineering & Execution Safety — v4.6.0

## 1. الغرض

تتكون الحزمة من مهارتين متكاملتين بمسؤوليتين منفصلتين:

- `execution-plan-engineering`: تحليل مصادر العمل والمتطلبات، اكتشاف الوضع الحالي والفجوات، تفكيك الأعمال إلى مراحل ومهام، بناء الاعتماديات والموجات، ضمان التتبع، واعتماد جاهزية الخطة.
- `execution-safety`: تنفيذ المهام ضمن النطاق المعتمد، وحماية تغييرات المستخدم والمستودع، وفحص الملكية والتوازي الفعلي، والتحقق من النتائج والأدلة والاستعادة، ثم إعادة عقد تسليم قابل للتحقق إلى المهارة الرئيسية.

**الفصل الحاكم:** الخطة تحدد ما ينبغي فعله وكيفية تنظيمه؛ مهارة السلامة تنفذ وتتحقق من العمل الفعلي. `PARALLEL_CANDIDATE` ليس تصريحاً بالتوازي الفعلي، و`READY_FOR_REVIEW` ليس قرار إغلاق `DONE`.

## 2. مكونات الحزمة

| المسار | المسؤولية |
|---|---|
| `execution-plan-engineering/SKILL.md` | المهارة الرئيسية لهندسة الخطة |
| `execution-safety/SKILL.md` | المهارة المساندة لسلامة التنفيذ |
| `execution-plan-engineering/templates/execution-plan.md` | قالب الخطة المقروء |
| `execution-plan-engineering/templates/plan-manifest.template.json` | قالب بيان الخطة 2.0.0 (`WorkPackage`-centric) |
| `execution-plan-engineering/templates/execution-plan.schema.json` | JSON Schema Draft 2020-12 للبيان 2.0.0 |
| `execution-plan-engineering/templates/legacy/execution-plan-v1.0.0.schema.json` | مخطط التوافق والفحص للبيانات القديمة 1.0.0 فقط |
| `execution-plan-engineering/templates/legacy/execution-plan-v1.1.0.schema.json` | مخطط التوافق والفحص للبيانات القديمة 1.1.0 فقط |
| `execution-plan-engineering/templates/handoff-contract.json` | عقد تسليم 2.2.0 الأساسي (`work_package_id`)، بما فيه ضوابط المخاطر ودليل التوازي الفعلي |
| `execution-plan-engineering/templates/handoff-contract.schema.json` | مخطط عقد التسليم 2.2.0 |
| `execution-safety/templates/handoff-contract.json` | نسخة متطابقة من عقد التسليم لاستخدام المهارة المساندة |
| `execution-safety/templates/execution-gates.md` | سجل بوابات سلامة التنفيذ G0–G8 |
| `execution-plan-engineering/templates/risk-assessment-matrix.md` | مصفوفة المخاطر الموحدة ومعايير التقييم والتصعيد |
| `execution-plan-engineering/validation/validate_plan.py` | تحقق JSON Schema، والتتبع، والبوابات، والأدلة، والمخاطر، وDAG والجدولة |
| `execution-plan-engineering/validation/validate_handoff.py` | تحقق عقد التسليم ومطابقته للخطة المرجعية ومراجعة مراجع أدلته |
| `execution-plan-engineering/validation/validate_bundle.py` | تحقق الاتساق بين المهارتين والعقود والإصدارات والملفات |
| `execution-plan-engineering/validation/assess_plan_quality.py` | حساب مؤشرات جودة الخطة والمسار الحرج |
| `execution-plan-engineering/validation/validate_contracts.py` | تحقق العقود المستقلة (`WorkPackage`/`Execution`/`Verification`/`VerificationRecord`/`ADR`) |
| `execution-plan-engineering/validation/validate_markdown_sync.py` | تحقق تطابق ملفات Markdown المقسّمة مع `execution-plan.json` |
| `execution-plan-engineering/templates/contracts/` | مخططات العقود المستقلة وقرارات المعمارية ADR |
| `execution-plan-engineering/templates/plan-bundle/` | قوالب المجلد المقسّم (`README`, `phase`, `decisions`, `change-log`) |
| `execution-plan-engineering/validation/migrate_manifest.py` | ترحيل بيان 1.0.0 إلى 1.1.0 دون اعتماد تلقائي |
| `execution-plan-engineering/validation/test_*.py` | اختبارات الوحدة والـSchema والتكامل |
| `execution-plan-engineering/validation/skill-validation-suite.md` | تعريف سيناريوهات التأهيل السلوكي الـ70 |
| `execution-plan-engineering/validation/run_behavioral_qualification.py` | مشغّل تأهيل مضبوط ينشئ مستودعات تجريبية ويشغل سيناريوهات الأدوار |

## 3. حدود المسؤولية

| النشاط | المهارة المالكة |
|---|---|
| اكتشاف المصادر وتحليل المتطلبات | `execution-plan-engineering` |
| تسجيل الوضع الحالي والفجوات | `execution-plan-engineering` |
| تقسيم المراحل والمهام والقبول | `execution-plan-engineering` |
| DAG وموجات الجدولة المرشحة | `execution-plan-engineering` |
| بوابات جاهزية الخطة PG0–PG8 | `execution-plan-engineering` |
| فحص Git وحماية تعديلات المستخدم | `execution-safety` |
| ملكية الملفات وسلامة التوازي الفعلي | `execution-safety` |
| التنفيذ والاختبارات والأدلة والاستعادة | `execution-safety` |
| عقد التسليم G0–G8 | `execution-safety` |
| مراجعة التسليم وتحديث حالة الخطة/المهمة | `execution-plan-engineering` |

## 4. الإصدارات والعقود

| المكوّن | الإصدار |
|---|---|
| الحزمة | `4.6.0` |
| `execution-plan-engineering` | `4.6.0` |
| `execution-safety` | `4.6.0` |
| Plan Manifest Schema | `2.0.0` |
| Inter-Skill Handoff Contract | `2.2.0` |
| Risk Assessment Matrix | `1.0.0` |

تدعم الحزمة فحص بيان 1.0.0 القديم لأغراض الاطلاع والترحيل، لكنها لا تسمح بتأهيل خط أساس باستخدامه. كل خطة جديدة يجب أن تستخدم بيان 1.1.0. عند ترحيل بيان قديم، تُنشأ بوابات PG0–PG8 بحالة `NOT_RUN` ويبدأ سجل الأدلة فارغاً؛ لا تُحوّل نتائج قديمة إلى `PASS` تلقائياً.

## 5. التثبيت

تتطلب أدوات التحقق Python 3.10 أو أحدث واعتمادية `jsonschema` المتوافقة مع Draft 2020-12:

```bash
python3 -m pip install -r execution-plan-engineering/requirements.txt
```

لا تحتاج ملفات Markdown إلى تثبيت إضافي، لكن لا يجوز تجاوز مخططات التحقق أو اعتبار الفحص اليدوي بديلاً عنها عند تسليم المهام.

## 6. الاستخدام الأساسي

### إنشاء خطة

1. استخدم `execution-plan-engineering` لتحليل جميع المصادر ذات الصلة وتسجيل حدود الفحص.
2. التقط المتطلبات الذرية مع المحافظة على النصوص الأصلية ومراجع المصدر.
3. افحص الوضع الحالي وسجل الأدلة والفجوات، مع التمييز بين غير موجود وغير مكتشف وغير قابل للتحقق.
4. اربط كل متطلب داخل النطاق بمهام ومعايير قبول وطرق تحقق.
5. أنشئ DAG وموجات تنفيذ، ولا تخلط بين أهلية الجدولة وسلامة التنفيذ الفعلية.
6. سجل PG0–PG8 و`evidence_registry` في البيان المنظم.
7. لا تعتمد خط الأساس حتى تجتاز جميع بوابات التخطيط التسع وتنجح أدوات التحقق.

### فحص بيان الخطة

```bash
python3 execution-plan-engineering/validation/validate_plan.py path/to/execution-plan.json
python3 execution-plan-engineering/validation/validate_plan.py path/to/execution-plan.json --require-baseline
```

يكون جذر الأدلة افتراضياً هو مجلد البيان. عند وضع الأدلة في جذر المشروع، مرره صراحةً:

```bash
python3 execution-plan-engineering/validation/validate_plan.py path/to/execution-plan.json --require-baseline --evidence-root <project-root>
```

### فحص عقد التسليم

```bash
python3 execution-plan-engineering/validation/validate_handoff.py path/to/handoff.json --plan path/to/execution-plan.json --evidence-root <project-root>
```

يتحقق المدقق من مخطط العقد، وهوية المهمة، والنطاق، ومعرفات المتطلبات ومعايير القبول، والموجة، والاعتماديات، وبوابات G0–G8، والأدلة ووجود ملفاتها، ومعايرة المخاطر، وضوابط الاستعادة والمراجعة والتفويض، ودليل بوابة التوازي الفعلي. يتطلب مستوى HIGH مراجعة مستقلة ودليل خطة استعادة ومالكاً مسمى؛ ويتطلب CRITICAL تفويضاً محدد النطاق ونافذة تنفيذ ومعايير توقف وتحققاً بعد الإجراء.

### فحص الحزمة والاختبارات

```bash
python3 execution-plan-engineering/validation/validate_bundle.py
python3 -m unittest discover -s execution-plan-engineering/validation -p 'test_*.py' -v
```

## 7. الأدلة وحالات الإنجاز

- كل دليل في `evidence_registry` أو عقد التسليم له معرف فريد، ونوع، ووقت، ومنتج، ونتيجة، وحالة، ومراجع دعم واضحة.
- عند استخدام `FILE` أو `COMMAND_OUTPUT` أو `TEST_REPORT` يجب أن يكون المرجع مساراً نسبياً إلى جذر الأدلة وأن يشير إلى ملف موجود داخل هذا الجذر.
- ترفض الأدوات المسارات المطلقة و`..` والروابط الرمزية التي تخرج من جذر الأدلة.
- أي دليل محلي معلّم `CURRENT` يجب أن يشير إلى ملف موجود حتى لو كانت نتيجته `FAIL` أو `INCONCLUSIVE`؛ أما إثبات القبول فيتطلب `CURRENT/PASS`. لا تقبل المسارات المطلقة أو صيغ Windows أو `..` أو الروابط الرمزية الخارجة من جذر الأدلة.
- مهمة `DONE` تتطلب دليلاً لكل معيار قبول مرتبط بها، وكل متطلب `VERIFIED` يتطلب دليلاً محلياً صالحاً لكل معيار قبول مرتبط به.
- وجود ملف الدليل لا يثبت صحة محتواه؛ لا تزال المراجعة الموضوعية مطلوبة.

## 8. التخطيط والبوابات

بوابات التخطيط `PG0–PG8` مستقلة عن بوابات التنفيذ `G0–G8`. جميع بوابات PG إلزامية لاعتماد خط الأساس، ولا تستخدم `NOT_APPLICABLE`. كل `PASS` يجب أن يرتبط بمراجع أدلة مسجلة وموجودة.

في عقد التسليم، تعني `READY_FOR_REVIEW` أن تنفيذ المهمة جاهز لمراجعة مالك الخطة وفق متطلبات العقد؛ لا تعني أن المهارة المساندة تملك إغلاق المهمة. ولا يسمح بوجود عوائق في هذا الوضع.

## 9. مصفوفة المخاطر الموحدة

تستخدم المهارتان الملف `execution-plan-engineering/templates/risk-assessment-matrix.md` مرجعاً وحيداً. يتضمن ستة عوامل وأوزاناً محددة، ونطاقات تقييم من 1 إلى 5، وحدود مستويات، ومحفزات تصعيد حرجة صريحة تمنع المتوسط من إخفاء أثر الإنتاج أو المال أو الأسرار أو العمليات الخارجية غير القابلة للعكس. إذا نقصت البيانات، يسجل التقييم `UNASSESSED/UNKNOWN` مع `hard_escalation_triggers: null` ولا يُستنتج مستوى منخفض، ويُمنع اعتماد خط أساس أو تسليم جاهز بمخاطر غير مقيمة. بعد التقييم، تكون `hard_escalation_triggers` مصفوفة؛ ولا تعني `[]` سوى أن كل محفز قد فُحص وثبت عدم انطباقه. يمنع خفض المستوى المحسوب، ويسمح برفعه فقط مع `manual_escalation_rationale` موثق.

لعقد التسليم حقول `risk_controls` إلزامية: مستوى MEDIUM يتطلب نهج استعادة، وHIGH يتطلب مالك استعادة ودليل خطة استعادة `CURRENT/PASS` ومراجعة مستقلة ناجحة لها مراجع أدلة `CURRENT/PASS`، ويجب أن تكون بوابة G6 `PASS` للمخاطر HIGH/CRITICAL. وCRITICAL يضيف خطة استعادة متحققاً منها ونافذة تنفيذ ومعايير توقف وتحققاً بعد الإجراء وتفويضاً محدد النطاق مع دليل موافقة `CURRENT/PASS`. كما يفصل العقد بين أهلية التوازي التخطيطية وبوابة التنفيذ الفعلي؛ لا تقبل `PASS` في `actual_execution_gate` دون مراجع أدلة ملفات `CURRENT/PASS` موجودة.

## 10. ترحيل بيان 1.0.0

```bash
python3 execution-plan-engineering/validation/migrate_manifest.py old-execution-plan.json new-execution-plan.json
```

المصدر لا يُعدّل. إذا كان ملف الوجهة موجوداً، يتوقف الأمر؛ استخدم `--force` فقط بعد حفظ نسخة منه. راجع `MIGRATION-v3.0-to-v3.1.md`. يجب إعادة تقييم جميع بوابات PG وإضافة الأدلة بنفسك؛ لا يمنح الترحيل اعتماداً تلقائياً.

## 11. بنية مقترحة داخل المشروع المستهدف

```text
<project-root>/docs/plans/<plan-slug>/
├── README.md
├── execution-plan.json
├── execution-plan.md          # اختياري: ملخص تنفيذي
├── decisions.md
├── change-log.md
├── phases/
│   ├── P1-<phase-slug>.md
│   └── P<n>-<phase-slug>.md
└── evidence/
    ├── PG0-source-review.md
    ├── PG1-requirement-trace.md
    └── ...
```

يمكن إضافة مرحلة `P0` فقط عند وجود مرحلة تأسيس حقيقية؛ ليست مرحلة إلزامية أو مجرد رقم شكلي.

## 12. تشغيل التأهيل السلوكي المضبوط

تتضمن الحزمة مشغّلاً لـ70 سيناريو تغطي هندسة الخطة وسلامة التنفيذ والتكامل بين المهارتين. ينشئ المشغّل مستودعات اصطناعية معزولة، ويستخدم مدققات البيان والتسليم والحزمة الفعلية، ويفحص عمليات Git محلية وقرارات الحماية، ثم يحفظ النتيجة والدليل لكل سيناريو.

```bash
python3 execution-plan-engineering/validation/run_behavioral_qualification.py --output-dir ./qualification-output
```

لا يستبدل هذا التشغيل اختبار نموذج وكيل مستقل داخل VS Code أو Antigravity. إنه تأهيل مضبوط قائم على محاكاة أدوار Planner/Executor/Integration Reviewer والتحقق الآلي من النتائج. يجب تسجيل أي تشغيل فعلي لوكلاء مستقلين وبيئة محرر كحملة منفصلة، وعدم الخلط بينه وبين نتائج المحاكاة.

نتائج الحملة المرفقة موجودة في `qualification-evidence/controlled-role-simulation/`، وتشمل JSON وCSV والتقرير والأدلة ومستودعات السيناريو. حالة هذه الحملة `70/70 PASS`. لا تعني هذه النتيجة اعتماداً إنتاجياً شاملاً أو اختبار قواعد بيانات/واجهات خارجية/بيانات إنتاج حقيقية.

## 13. حدود التحقق

المدققات تثبت توافق البيانات مع المخططات، سلامة الإحالات، قواعد التتبع، الاعتماديات، الموجات، وجود ملفات الأدلة، توافق عقد التسليم، وصحة حساب المخاطر وفق القواعد المنشورة. لكنها لا تستطيع وحدها إثبات اكتمال فهم المصادر، أو صحة المحتوى الدلالي للدليل، أو واقعية تقسيم العمل، أو سلامة تشغيل التوازي في بيئة حية. هذه أمور تحتاج إلى مراجعة موضوعية واختبارات سلوكية على مشاريع تجريبية.

لا تدّعي الحزمة الخلو المطلق من العيوب؛ أي تأهيل صالح يجب أن يحدد الإصدار والبيئة ومجموعة الاختبارات المنفذة والأدلة والفجوات التي بقيت `NOT_RUN` أو `BLOCKED`.
