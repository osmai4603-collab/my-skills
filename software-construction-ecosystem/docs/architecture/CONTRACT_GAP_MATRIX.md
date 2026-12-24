# مصفوفة فجوات عقود اكتشاف المشروع والاختيار الديناميكي

| السجل المقترح | العقد الحالي المرجعي | القرار | المالك | المستهلكون | الإصدار |
|---|---|---|---|---|---|
| `ProjectClassificationRecord` | `ProjectContext@1.0.0` | `EXTEND` باقتباس التصنيف كبيانات توجيهية مسجلة في دليل الاستقبال وليس حقلًا schema دون قرار تغيير عقدي | `delivery-orchestrator` | المنسق، المعماري، محلل المتطلبات | 1.0.0 |
| `RoleSelectionDecision` | `Handoff@2.0.0` و`ROLE.yaml` | `NEW_CONTRACT_PROPOSED` فقط كحزمة إرشادية؛ لا schema مشترك حتى اكتمال حالات الملكية | `delivery-orchestrator` | المنسق، الملاك، المدققون | مقترح، غير منشأ |
| `EvidenceClassification` | `source_refs` و`assumptions` في `ProjectContext@1.0.0` | `EXTEND` كأحكام توثيقية مرتبطة بالعقد الحالي | `requirements-analyst` | جميع الأدوار التي تستخدم الأدلة | 1.0.0 |
| `TechnologyDecisionRecord` | `ArchitectureDecision@1.0.0` | `REUSE` مع إبقاء اسم التقنية والسياق والبدائل في الحقول الموجودة؛ لا تغيير schema | `solution-architect` | المنسق، مهندسو البناء، المدقق المستقل | 1.0.0 |
| `DAGExecutionBlueprint` | `WorkPackage@1.0.0` و`Handoff@2.0.0` | `EXTEND` كسياق خطة، مع الحفاظ على العقدين كحدود الآلية | `delivery-orchestrator` | المنسق، منفذو الحزم | 1.0.0 |
| `StopEscalationRecord` | لا يوجد عقد مشترك مطابق | `NEW_CONTRACT_PROPOSED` | `delivery-orchestrator` | جميع الأدوار والموافقات البشرية | مقترح، غير منشأ |
| `SkillEligibilityDecision` | `CONFORMANCE_INVENTORY.md` و`skill-control-matrix.csv` | `REUSE` للبيانات المرجعية؛ قرار الأهلية سجل تنفيذي خارج المخطط المشترك | `delivery-orchestrator` | المنسق، مالك المهارة | غير عقدي |

## قواعد الملكية والتوافق

- لا يُنشأ سجل مقترح جديد قبل اعتماد صريح لحقول الملكية والإصدارات والمستهلكين.
- لا يُستخدم عقد Legacy لإيحاء بإصدار أحدث؛ ثوابت الإصدارات والتوافق تبقى كما هي في `CONTRACTS_OVERVIEW.md`.
- `ProjectClassificationRecord` لم ينشأ ويكون الامتداد المنطقي لحقل التصنيف خارج عقد JSON حتى تظهر فائدة فعلية ملزمة.
- أي تمديد لاحق لـ`ProjectContext` يتطلب MAJOR/MINOR impact analysis ورفع عقد وإضافة مثال وصلاحية ووفقًا لأداة التحقق.
