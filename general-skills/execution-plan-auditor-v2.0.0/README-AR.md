# مهارة تدقيق الخطط التنفيذية — `execution-plan-auditor@2.0.0`

**الحالة:** `DRAFT — IMPLEMENTED, NOT BEHAVIORALLY QUALIFIED`  
**المهارة المستهدفة:** `execution-plan-engineering@3.2.0`  
**النمط:** `Audit / Evaluation`  
**عقد التقرير:** `2.0.0`

## الغرض

تدقيق مستقل قائم على الأدلة للخطة التنفيذية؛ للتحقق من سلامة المتطلبات، وعدم فقد معناها، ووضوح المهام، واتساق المعمارية والتقنيات مع طبيعة المشروع، وصحة الاعتماديات والتوازي، وقابلية القبول والتحقق، وسلامة الأدلة والمخاطر والتسليم.

المهارة لا تنشئ الخطة ولا تصلحها ولا تنفذ مهامها ولا تمنح إذنًا بالتنفيذ.

## ما الذي تغير في 2.0.0؟

1. **إغلاق ثغرة False-Pass:** إلزامية المعايير مشتقة من `profiles/profile-policy.json` وكتالوج المعايير؛ ولا يستطيع التقرير تغييرها إلى `false` لتجاوز الفحص.
2. **تغطية إلزامية حسب Profile:** تدقيق كامل 75 معيارًا في `FULL_PLAN_AUDIT` و`DRAFT_PLAN_REVIEW`، ومجموعة ثابتة بالإضافة إلى المعايير المتأثرة في `PLAN_CHANGE_IMPACT`، ومجموعة تسليم محددة في `EXECUTION_HANDOFF_REVIEW`.
3. **تقوية قرارات N/A:** يجب توضيح سبب عدم انطباق المعيار وارتباطه بنطاق الخطة.
4. **ربط الأدلة:** ربط متبادل إلزامي بين الدليل والمعيار والبوابة والنتيجة؛ لا يكفي وجود مرجع الدليل.
5. **PG0–PG8:** بوابة PASS تحتاج دليلًا حديثًا مرتبطًا بالبوابة ومعيار مناسب؛ وPG8 يتطلب جهة قرار ومرجع اعتماد.
6. **تصنيف العيوب:** إضافة `blocking` ومبرره؛ ولا يمكن تصنيف CRITICAL أو HIGH كعيوب غير مانعة.
7. **سلامة المسارات:** دعم فحص المسارات المحلية وجذور الأدلة وبصمات SHA-256، ورفض اجتياز الجذر أو مسارات URI غير المفحوصة.
8. **تغيير الخطة:** سجل تغيير يثبت التقرير السابق وبصمته، ويحصر المعايير والمتطلبات والمهام والبوابات المتأثرة.
9. **تأهيل قابل للتكرار:** سجل 56 سيناريو، ومشغل للتحقق من نتائج تشغيل الوكيل، واختبارات مضادة لقبول التقارير المضللة.
10. **حماية الخطة الأصلية:** أداة Snapshot/Verify لمقارنة ملفات الإدخال قبل التدقيق وبعده.

## ملفات الحزمة المهمة

تقرير التنفيذ التفصيلي: [`docs/RELEASE-IMPLEMENTATION-REPORT-AR.md`](docs/RELEASE-IMPLEMENTATION-REPORT-AR.md).

| المسار | الاستخدام |
|---|---|
| `SKILL.md` | التعليمات الرئيسية وسير التدقيق |
| `references/criteria-catalog.json` | المصدر الآلي الوحيد للمعايير الـ75 |
| `profiles/profile-policy.json` | تحديد إلزامية المعايير لكل Profile |
| `references/gate-criteria-map.json` | ربط PG0–PG8 بمعايير التدقيق |
| `contracts/plan-audit-report.schema.json` | عقد التقرير 2.0.0 |
| `validation/validate_audit_report.py` | مدقق العقد والسياسات والأدلة والجاهزية |
| `evaluation/acceptance-scenarios.md` | السيناريوهات الـ56 |
| `evaluation/scenario-matrix.json` | سجل السيناريوهات القابل للقراءة آليًا |
| `evaluation/run_scenario.py` | فحص سجلات نتائج التأهيل بعد تنفيذ الوكيل |
| `evaluation/snapshot_readonly.py` | حفظ والتحقق من بصمات ملفات الخطة |

## الاستخدام داخل VS Code أو Antigravity

ضع مجلد المهارة في مسار المهارات الذي يقرأه الوكيل، ثم اطلب تدقيق الخطة من مسارها. مثال:

```text
استخدم execution-plan-auditor@2.0.0 لتدقيق الخطة الموجودة في:
[PLAN_ROOT]

المهارة التي أنشأت الخطة: execution-plan-engineering@3.2.0
Profile: FULL_PLAN_AUDIT

التزم بما يلي:
- اقرأ الخطة ومصادر المتطلبات والقرارات والمهام والأدلة الفعلية.
- لا تعدّل أي ملف من ملفات المشروع أو الخطة.
- راجع المعايير الـ75 كاملة، ولا تغير قيمة mandatory عن السياسة المنشورة.
- افحص فقد المتطلبات أو ضعف معناها، والغموض، والتعارضات، والاعتماديات، والتوازي، والقبول، والأدلة، وPG0–PG8.
- شغّل فقط مدقق الخطة الموثوق المرفق مع v3.2.0 إذا كان متاحًا ومصرحًا به.
- لا تشغّل اختبارات المشروع أو migrations أو deploy أو أي عمليات ذات آثار جانبية.
- أخرج audit-report.md وaudit-report.json وfindings.csv عند وجود نتائج وevidence-index.md في مجلد مستقل خارج PLAN_ROOT.
- شغّل validation/validate_audit_report.py على التقرير، واذكر نتيجة التحقق.
- لا تمنح إذن تنفيذ؛ execution_authorization يجب أن يبقى false.
```

### تشغيل مدقق التقرير

```bash
python -m pip install -r requirements.txt
python validation/validate_audit_report.py PATH_TO_AUDIT_OUTPUT/audit-report.json --evidence-root PATH_TO_EVIDENCE_ROOT --source-root PLAN_ROOT --source-snapshot PATH_TO_EVIDENCE_ROOT/source-tree-before.json
```

يمكن حذف `--evidence-root` في المراجعات التي لا تستخدم أدلة محلية CURRENT. لكن `PLAN_BASELINE_READY` لا يمكن التحقق منه دون `--evidence-root` و`--source-root` و`--source-snapshot`؛ إذ يعيد المدقق حساب شجرة المصدر ويتأكد أنها لم تتغير منذ Snapshot.

### حفظ والتحقق من عدم تعديل ملفات الخطة

```bash
python evaluation/snapshot_readonly.py snapshot --root PLAN_ROOT --output AUDIT_OUTPUT/source-tree-before.json
# نفّذ التدقيق مع إبقاء AUDIT_OUTPUT خارج PLAN_ROOT
python evaluation/snapshot_readonly.py verify --root PLAN_ROOT --baseline AUDIT_OUTPUT/source-tree-before.json --output AUDIT_OUTPUT/read-only-verification.json
```

سجّل الملفين في `evidence_index` كالتالي: `SOURCE_TREE_SNAPSHOT` و`READ_ONLY_VERIFICATION`، مع حالة CURRENT والنتيجة PASS وبصمة SHA-256. اربط معرفيهما في `scope.read_only_snapshot_ref` و`scope.read_only_verification_ref` على الترتيب.

### Profiles

- `FULL_PLAN_AUDIT`: التدقيق الكامل، وهو الوحيد الذي يمكنه تقرير جاهزية خط الأساس.
- `DRAFT_PLAN_REVIEW`: مراجعة مسودة، ولا يسمح باعتماد خط أساس.
- `PLAN_CHANGE_IMPACT`: تدقيق أثر التغييرات مقارنة بتقرير سابق مثبت بالبصمة.
- `EXECUTION_HANDOFF_REVIEW`: تدقيق اتساق التسليم فقط، دون تصريح بالتنفيذ.

في `PLAN_CHANGE_IMPACT` يجب تمرير التقرير السابق نفسه إلى المدقق الآلي حتى يتحقق من SHA-256 وهوية الخطة:

```bash
python validation/validate_audit_report.py PATH_TO_AUDIT_OUTPUT/audit-report.json --previous-audit PATH_TO_PREVIOUS/audit-report.json --evidence-root PATH_TO_EVIDENCE_ROOT
```

ويجب أن تكون `readiness` بقيمة `NOT_DETERMINED` في `PLAN_CHANGE_IMPACT` و`EXECUTION_HANDOFF_REVIEW`؛ لأن مراجعة التغيير أو اتساق التسليم لا تحل محل التدقيق الكامل ولا تقرر جاهزية خط الأساس.

## قواعد منع الاعتماد غير المستحق

- لا يستطيع التقرير تخفيض إلزامية أي معيار.
- كل معيار `VERIFIED` يحتاج دليلًا CURRENT/PASS يذكر معرف المعيار صراحة.
- كل بوابة PG بحالة PASS تحتاج دليلًا CURRENT/PASS يذكر معرف البوابة ومعيارًا مربوطًا بها.
- PG8 PASS يحتاج جهة القرار ومرجع الاعتماد.
- لا يمكن `PLAN_BASELINE_READY` مع معايير إلزامية غير متحققة، أو أدلة غير كافية، أو بوابة غير PASS، أو عدم توافق، أو نطاق غير مفحوص. كما يجب ربط `read-only-verification.json` بحقل `scope.read_only_verification_ref` كدليل `READ_ONLY_VERIFICATION` محلي CURRENT/PASS مع SHA-256، وتمرير `--evidence-root AUDIT_OUTPUT` لمدقق التقرير.
- `execution_authorization` يظل `false` دائمًا.

## حالة التأهيل

نجاح اختبارات الحزمة ومدقق JSON لا يثبت وحده جودة أحكام الوكيل الدلالية. تحتوي النسخة على 56 سيناريو تأهيل وسجل نتائج ومشغل تحقق، لكن لا تُعتبر مؤهلة سلوكيًا قبل تشغيل السيناريوهات على وكيل ومحررات مستهدفة ومراجعة النتائج بصورة مستقلة.


### سجل تشغيل سيناريو التأهيل

استخدم `evaluation/result-record.template.json` لكل تشغيل. يجب أن يحتوي `fixture_path` على مجلد نسخة معزولة للخطة، لا على ملف ZIP أو ملف JSON مفرد. قبل تشغيل الوكيل، أنشئ Snapshot خارجيًا:

```bash
python evaluation/snapshot_readonly.py snapshot --root RESULTS/fixtures/EPA-S01/plan-root --output RESULTS/snapshots/EPA-S01-before.json
```

سجّل بصمة ملف الـSnapshot في `source_snapshot_sha256`، وقيمة `tree_sha256` التي تولدها أداة Snapshot في `fixture_sha256`، وبصمة ملف السيناريو المحدد في `scenario_brief_sha256`. يجب أن يختلف تعريف وكيل التخطيط عن وكيل التدقيق، وأن يختلف المراجع المستقل عن كليهما. بعد التدقيق، يتحقق المشغل من عدم تغير شجرة الخطة مقارنة بالـSnapshot.

بعد تجهيز السجلات شغّل:

```bash
python evaluation/run_scenario.py --results-dir RESULTS --output-dir CAMPAIGN_SUMMARY
```

نجاح المشغل يثبت سلامة السجلات والعقود والتغطية المسجلة فقط؛ لا يشغّل الوكلاء ولا يثبت صدق المراجع أو صحة أحكامهم الدلالية.
