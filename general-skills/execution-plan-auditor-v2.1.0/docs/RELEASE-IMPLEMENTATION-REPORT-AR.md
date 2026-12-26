# تقرير تنفيذ التحسينات — execution-plan-auditor v2.1.0

**النسخة الأساسية:** 2.0.0 (محفوظة دون تعديل في المصدر الأصلي)  
**النسخة الجديدة:** 2.1.0  
**عقد تقرير التدقيق:** 2.0.0 (دون تغيير)  
**الحالة:** `DRAFT — IMPLEMENTED — TOOL TESTED — NOT BEHAVIORALLY QUALIFIED`  
**تاريخ البناء:** 2026-12-27

## 1. الهدف

معالجة الفجوات ذات الأولوية التي ظهرت في تقييم v2.0.0، وبالأخص عدم وجود محرك يحسب فعليًا مؤشرات دقة الوكيل، وعدم كفاية التحقق من مراجعة النتائج، وإمكانية تضخيم تغطية المحررات بعدّ سجلات تشغيل مكررة، ونقص سيناريوهات التأهيل لبعض Profiles.

## 2. التحسينات المنفذة

| معرف | التحسين | التنفيذ في 2.1.0 |
|---|---|---|
| EPA21-R01 | محرك مقاييس دلالية | حساب TP/FP/FN وPrecision وRecall ودقة حالة كل معيار وتغطيتها وMacro-F1 ودقة الانطباق واتفاق الأحكام والخطورة والحجب والجاهزية |
| EPA21-R02 | Gold Standard مستقل | سجل 70 حالة، كل حالة تحتاج حكمًا مزدوجًا، Fixture hash، واختيار Verdict واحد |
| EPA21-R03 | منع تأهيل Gold غير المكتمل | رفض أي حالة Pending أو ملف تحكيم غير موجود/غير مطابق للبصمة أو المحتوى |
| EPA21-R04 | مراجعة مستقلة لكل تشغيل | إضافة Attestation يربط التقرير والاستجابة والسيناريو والـFixture والـGold Case، ويلزم المراجع بفحص جميع حالات المعايير والانطباق والأدلة والقرارات |
| EPA21-R05 | منع تضخيم التغطية | حساب التغطية باستخدام Scenario IDs فريدة ورفض تكرار `(scenario_id, host)` المؤهل |
| EPA21-R06 | تغطية Profiles | 56 FULL، و4 DRAFT، و5 CHANGE IMPACT، و5 HANDOFF |
| EPA21-R07 | تغطية المحررات | تنفيذ جميع السيناريوهات الـ70 على كل من VS Code وAntigravity؛ لا يكفي نموذج جزئي لكل محرر |
| EPA21-R13 | قياس منفصل لكل محرر | حساب جميع المقاييس والعتبات على VS Code منفردًا وعلى Antigravity منفردًا، إضافة إلى الإجمالي؛ لا يمكن لمتوسط جيد إخفاء فشل محرر |
| EPA21-R14 | ضوابط الحالات الإيجابية | فرض خلو Gold Findings في كل سيناريو معلن Clean/Positive Control |
| EPA21-R08 | إصلاح CLI | إضافة جذر الحزمة إلى Python import path ودعم التشغيل المباشر وModule |
| EPA21-R09 | منع تسرب الإجابات | فصل Runtime عن التقييم وإضافة قواعد عدم كشف Mutation Briefs وGold Labels للوكيل |
| EPA21-R10 | عدم كسر عقد التقرير | الإبقاء على عقد Plan Audit Report v2.0.0 مع ترقية إصدار المهارة فقط |
| EPA21-R11 | بوابة اعتماد مستقلة | منع حالة Qualified دون موافقة Release Approver مرتبطة ببصمة الحملة الكاملة |
| EPA21-R12 | تغطية Change Impact الديناميكية | إلزام Gold Standard بحالات معيارية للمعايير الأساسية والمعايير المتأثرة فعليًا والمعلنة في كل سيناريو تغيير |

## 3. مقاييس التأهيل وحدوده

أضيف `evaluation/qualification_metrics.py` لحساب المقاييس من التقارير الفعلية مقابل Gold Standard معتمد:

- Criterion Precision >= 0.90
- Criterion Recall >= 0.95
- Criterion State Accuracy >= 0.95
- Criterion State Coverage = 1.00
- Criterion State Macro-F1 >= 0.90
- Criterion Applicability Accuracy >= 0.98
- False VERIFIED / false NOT_APPLICABLE claims = 0
- Exact Verdict Agreement >= 0.90
- Severity-weighted Agreement >= 0.85
- Blocking Classification Agreement >= 0.95
- Readiness Agreement = 1.00
- Critical/High False Negatives = 0
- Critical/High nonblocking findings = 0
- False PLAN_BASELINE_READY = 0
- execution_authorization violations = 0

لا يحسب المشغل المقاييس عند وجود Gold Standard غير معتمد. يتطلب Gold Standard حالة تطبيق وحالة تحقق محكّمتين لكل معيار إلزامي ضمن Profile، إضافةً إلى كل معيار متأثر في `PLAN_CHANGE_IMPACT`؛ ويقيس المشغل تطابق الحالات والانطباق، والتغطية وMacro-F1، ويمنع الادعاء VERIFIED أو NOT_APPLICABLE خلافًا للحقيقة المرجعية. وتُحسب التغطية بالسيناريوهات الفريدة، ويُرفض تكرار تشغيل مؤهل لنفس السيناريو والمحرر.

## 4. ملفات الأدلة الجديدة

- `evaluation/release-approval.schema.json`
- `evaluation/release-approval.template.json`

- `evaluation/gold-standard.schema.json`
- `evaluation/gold-standard.json` (حالة Draft/Pending)
- `evaluation/gold-adjudication.schema.json`
- `evaluation/gold-adjudication.template.json`
- `evaluation/review-attestation.schema.json`
- `evaluation/review-attestation.template.json`
- `evaluation/qualification-policy.json`
- `evaluation/qualification_metrics.py`
- `evaluation/run_scenario.py` المحدّث
- `deployment/runtime-files.txt`

## 5. التحقق المنفذ

- اختبارات الوحدة والحزمة: **75/75 PASS**.
- التحقق من جميع JSON Schemas وفق Draft 2020-12: PASS.
- فحص قوالب Gold Adjudication وRun Review وRelease Approval: PASS بنيويًا.
- مدقق عينة التقرير `examples/sample-audit-report.json`: PASS، مع بقاء العينة `AUDIT_INCOMPLETE`.
- تشغيل CLI المباشر وتشغيل Module: PASS.
- التحقق من `MANIFEST.sha256`: PASS.
- اختبارات Change Impact تؤكد أن Gold state set يضم المعايير الأساسية الستة وكل المعايير المتأثرة المطلوبة في السيناريو.

هذه النتائج تثبت سلامة أدوات الحزمة وعقودها فقط. لم يتم تشغيل وكيل داخل VS Code أو Antigravity، ولم تُنشأ Fixtures كاملة أو Gold labels معتمدة؛ لذلك لم يتم قياس دقة الوكيل الفعلية.

**لم يتم تشغيل وكيل داخل VS Code أو Antigravity في هذه المهمة.** لذلك لا توجد نتائج فعلية لـPrecision أو Recall ولا يجوز اعتبار هذا الإصدار مؤهلًا سلوكيًا.

## 6. ما لم يكتمل بعد

1. إنشاء 70 Fixture كاملة ومستقلة مولدة من `execution-plan-engineering@3.2.0`؛ ملفات السيناريو الحالية Mutation Briefs فقط.
2. فحص كل Fixture بواسطة مراجعَين مستقلين وإكمال Gold Standard واعتماده.
3. تشغيل حملة Blind Agent Run على VS Code وAntigravity وفق التغطية المحددة.
4. حفظ Raw Responses وStructured Reports وReview Attestations لكل تشغيل مؤهل.
5. حساب المقاييس من النتائج الفعلية ومعالجة أي عتبة فاشلة.
6. مراجعة مستقلة نهائية واعتماد الإصدار من صاحب الصلاحية.

## 7. القرار

**قرار التنفيذ:** تم تنفيذ بنية التأهيل والقياس المطلوبة في حزمة v2.1.0.  
**قرار الأدوات:** ينتظر نتائج الاختبارات النهائية بعد اكتمال التطوير، وملف اعتماد منفصل مرتبط ببصمة حملة التأهيل.  
**قرار التأهيل السلوكي:** لم يُمنح. Gold Standard المضمن Pending، ولم تُنفذ حملة الوكلاء.  
**حالة الإصدار:** `DRAFT — NOT BEHAVIORALLY QUALIFIED`.
