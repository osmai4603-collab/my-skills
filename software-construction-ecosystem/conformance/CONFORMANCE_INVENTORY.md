# جرد تقييم مطابقة المهارات مع SKL-STD-001 v1.2.0

> هذا جرد آلي وسجلات خط أساس. لا يمثل أحكام مطابقة للمهارات.

- إجمالي ملفات المهارات: **87**
- ضوابط التقييم المجمعة: **47**
- صفوف المصفوفة: **4089**
- حالة التقييم الأولية لكل المهارات: `NOT_ASSESSED`
- معيار المرجع: `Published — Engineering Reference`

## أنواع السجلات

| النوع | العدد |
|---|---:|
| `LEGACY_COMPATIBILITY` | 15 |
| `QUALITY_GATE` | 7 |
| `ROLE_ATOMIC` | 65 |

## الأنماط الأساسية

| النمط كما ورد في المصدر | العدد |
|---|---:|
| Advisory / Research | 2 |
| Audit / Evaluation Skill | 7 |
| Construction / Implementation | 30 |
| Design / Specification | 35 |
| Diagnostic / Troubleshooting | 1 |
| Orchestration / Coordination | 1 |
| Orchestration / Workflow | 5 |
| Transformation / Migration | 5 |
| Verification / Evaluation | 1 |

## قواعد تفسير الجرد

1. ملفات المهارات العليا في `skills/` محفوظة كحزم توافق تاريخية، وتظل منفصلة عن المهارات الذرية في فهارس الأدوار.
2. ملفات بوابات الجودة السبعة جرى تضمينها في الجرد بمعرّفات محلية واضحة، لا باعتبارها معرفات Runtime.
3. وجود ملف أو مسار أو كلمة مفتاحية ينتج `candidate evidence` فقط، ولا يثبت أن المتطلب تحقق.
4. يجب على المراجع تحديد `APPLICABLE` أو `NOT_APPLICABLE` أو `CONDITIONAL` مع سبب، ثم فحص الدليل الفعلي وإصداره وسياقه.
5. لا يجوز إصدار `COMPLIANT` إلا بعد اكتمال الضوابط المنطبقة وبوابات G1–G4 وG6، وG5 عند انطباق التكامل، والمراجعات المستقلة.

## ملفات العمل

- `skill-inventory.json`: سجل الهوية والمسار والإصدار والنمط.
- `catalog/controls.json`: الضوابط الـ47 ومراجعها المعيارية.
- `baseline-assessments/`: نسخ خط أساس مولدة لا تُستخدم مباشرة للتحرير.
- `assessments/`: سجلات عمل مستقلة قابلة للمراجعة؛ إعادة التهيئة لا تستبدل السجلات الموجودة.
- `skill-control-matrix.csv`: صف لكل مهارة وضابط.
- `standard-clause-control-matrix.csv`: تتبع عناوين وفقرات المعيار المرقمة إلى الضوابط مباشرة أو عبر القسم الأب؛ لا يمثل ذلك إثبات استيفاء.
