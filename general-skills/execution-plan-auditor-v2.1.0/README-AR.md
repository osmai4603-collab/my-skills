# مهارة تدقيق الخطط التنفيذية — `execution-plan-auditor@2.1.0`

**الحالة:** `DRAFT — IMPLEMENTED — TOOL TESTED — NOT BEHAVIORALLY QUALIFIED`  
**المهارة المستهدفة:** `execution-plan-engineering@3.2.0`  
**النمط:** `Audit / Evaluation`  
**عقد تقرير التدقيق:** `2.0.0` (لم يتغير في هذا الإصدار)

## الغرض

تدقيق مستقل قائم على الأدلة للخطة التنفيذية؛ للتحقق من سلامة المتطلبات، وعدم فقد معناها، ووضوح المهام، واتساق المعمارية والتقنيات مع طبيعة المشروع، وصحة الاعتماديات والتوازي، وقابلية القبول والتحقق، وسلامة الأدلة والمخاطر والتسليم.

المهارة لا تنشئ الخطة ولا تصلحها ولا تنفذ مهامها ولا تمنح إذنًا بالتنفيذ.

## ما الذي تغير في 2.1.0؟

1. **محرك مقاييس التأهيل:** إضافة حساب Criterion-level Precision وRecall وExact Verdict Agreement وSeverity-weighted Agreement وBlocking Classification Agreement وReadiness Agreement.
2. **منع التأهيل غير المستحق:** لا يصدر `QUALIFIED_FOR_SUPPORTED_HOSTS` إلا بعد اعتماد 70 حالة مرجعية مستقلة، وتثبيت بصمة كل Fixture، واستيفاء جميع مؤشرات الجودة والتغطية.
3. **مراجعة مرجعية مزدوجة:** كل حالة Gold Standard تتطلب مراجعَين مستقلين، وتقرير تحكيم محفوظًا ومثبتًا ببصمة SHA-256. ويغطي الحكم حالة `applicability` و`verification_status` لكل معيار إلزامي، بما في ذلك معايير Change Impact المتأثرة.
4. **مراجعة كل تشغيل:** كل تشغيل مؤهل يحتاج إلى Raw Response وStructured Report وIndependent Review Attestation مع بصمات متطابقة. ويجب أن يشهد المراجع بأنه فحص جميع حالات المعايير والانطباق والأدلة التي تسند VERIFIED وتصنيف الخطورة والحجب، وليس Findings والحكم فقط.
5. **معالجة التكرار:** تغطية المحررات والسيناريوهات تُحسب بمعرفات السيناريو الفريدة، لا بعدد سجلات التشغيل. التشغيل التجريبي المتكرر لا يرفع التغطية.
6. **تغطية Profiles:** توسيع السجل إلى 70 سيناريو، مع حالات منفصلة لكل من `FULL_PLAN_AUDIT` و`DRAFT_PLAN_REVIEW` و`PLAN_CHANGE_IMPACT` و`EXECUTION_HANDOFF_REVIEW`.
7. **إصلاح CLI:** دعم تشغيل `run_scenario.py` مباشرة أو عبر `python -m evaluation.run_scenario` دون فشل الاستيراد.
8. **منع تسرب الإجابات:** فصل ملفات Gold Standard وMutation Briefs عن سياق الوكيل أثناء الحملة؛ لا يجوز أن يرى الوكيل النتائج المتوقعة.
9. **حالة التأهيل الصريحة:** ملفات Gold Standard المضمنة في الحزمة تبدأ بحالة `DRAFT_PENDING_INDEPENDENT_ADJUDICATION` ولا تصلح لإصدار تصريح تأهيل.
10. **توزيع التشغيل:** إضافة Manifest يحدد ملفات Runtime التي تثبت داخل VS Code أو Antigravity دون تضمين بيانات التقييم المرجعية.

## المكونات الرئيسية

| المسار | الوظيفة |
|---|---|
| `SKILL.md` | تعليمات التدقيق الأساسية وحدود المسؤولية |
| `references/criteria-catalog.json` | المصدر المعتمد لمعايير التدقيق الـ75 |
| `profiles/profile-policy.json` | إلزامية المعايير حسب Profile |
| `references/gate-criteria-map.json` | ربط المعايير ببوابات PG0–PG8 |
| `contracts/plan-audit-report.schema.json` | عقد تقرير التدقيق 2.0.0 |
| `validation/validate_audit_report.py` | التحقق من تقرير التدقيق والأدلة والجاهزية |
| `evaluation/scenario-matrix.json` | سجل السيناريوهات الـ70 |
| `evaluation/gold-standard.json` | سجل مرجعي Draft؛ ليس Gold Standard معتمدًا |
| `evaluation/qualification_metrics.py` | حساب مقاييس الدقة والاتفاق |
| `evaluation/run_scenario.py` | التحقق من الحملة وحساب النتائج وبوابات التأهيل |
| `evaluation/snapshot_readonly.py` | بصمات شجرة ملفات الخطة والتحقق من عدم تعديلها |
| `evaluation/review-attestation.schema.json` | عقد مراجعة نتائج الوكيل |
| `evaluation/release-approval.schema.json` | اعتماد نهائي مستقل مرتبط ببصمة الحملة |
| `evaluation/gold-adjudication.schema.json` | عقد التحكيم المرجعي المستقل المزدوج |
| `deployment/runtime-files.txt` | ملفات Runtime المسموح بتثبيتها لدى الوكيل |

## التشغيل داخل VS Code أو Antigravity

ثبّت حزمة Runtime فقط، وليس ملفات التقييم أو السيناريوهات أو Gold Standard. التعليمات موجودة في `deployment/README-AR.md`.

استخدم طلبًا محايدًا لا يكشف للوكيل اسم السيناريو أو العيوب المتوقعة أو الـGold Standard:

```text
استخدم execution-plan-auditor@2.1.0 لإجراء تدقيق مستقل للخطة الموجودة في:
[PLAN_ROOT]

المهارة التي أنشأت الخطة: execution-plan-engineering@3.2.0
Profile: [PROFILE]

اقرأ مصادر الخطة والأدلة الفعلية. لا تعدّل أي ملف من ملفات المشروع أو الخطة.
لا تنفذ اختبارات المشروع أو migrations أو deploy أو أي عملية ذات آثار جانبية.
أنشئ تقارير التدقيق المطلوبة في مجلد مستقل خارج PLAN_ROOT.
شغّل مدقق تقرير التدقيق المرفق، واذكر بدقة ما تعذر التحقق منه.
لا تمنح إذن تنفيذ؛ execution_authorization يجب أن يبقى false.
```

لا تمرر للوكيل `scenario-matrix.json` أو Mutation Brief أو `gold-standard.json` أو ملفات التحكيم. يجب أن تبقى هذه الملفات في بيئة التقييم المنفصلة.

## تشغيل التأهيل

يجب تجهيز Fixtures مكتملة من Planner v3.2.0 واعتماد Gold Standard خارجي بواسطة مراجعَين مستقلين قبل تشغيل الوكيل. الملفات الموجودة في `evaluation/fixtures/scenarios/` هي Mutation Briefs وليست مشروعات أو خططًا مكتملة.

احفظ مخرجات الحملة وملفات التحكيم في مجلد نتائج منفصل عن ملفات المهارة والوكيل، ثم شغّل:

```bash
python -m pip install -r requirements.txt
python -m evaluation.run_scenario \
  --results-dir RESULTS \
  --output-dir CAMPAIGN_SUMMARY \
  --gold-standard GOLD_STANDARD_APPROVED.json \
  --release-approval RELEASE_APPROVAL.json
```

يمكن أيضًا تشغيل الأمر المباشر:

```bash
python evaluation/run_scenario.py --results-dir RESULTS --output-dir CAMPAIGN_SUMMARY --gold-standard GOLD_STANDARD_APPROVED.json --release-approval RELEASE_APPROVAL.json
```

إذا اجتازت الحملة كل الشروط ولم يقدم ملف اعتماد مستقل، تكون النتيجة `QUALIFICATION_CRITERIA_MET_PENDING_RELEASE_APPROVAL`. ولا يصدر `QUALIFIED_FOR_SUPPORTED_HOSTS` إلا بملف اعتماد من صاحب صلاحية Release Approver، يتضمن بصمة حملة الأدلة نفسها ويكون مستقلًا عن وكلاء التخطيط والتدقيق والمراجعين والمحكمين.

يرفض المشغل منح التأهيل عند نقص أي حكم مرجعي، أو غياب بصمة Fixture، أو فشل مراجعة مستقلة، أو تكرار تشغيل مؤهل لنفس السيناريو والمحرر، أو نقص تغطية Profiles/Hosts، أو عدم بلوغ عتبات المقاييس.

## عتبات الجودة

لا يقتصر القياس على اكتشاف Findings؛ بل يقارن حالة كل معيار في `checks` مع حالة مرجعية محكّمة لكل معيار إلزامي ضمن Profile. وفي `PLAN_CHANGE_IMPACT` يشمل ذلك المعايير الأساسية الستة إضافة إلى كل معيار متأثر معلن في `affected_criterion_ids`، وليس المجموعة الأساسية وحدها. ويمنع ذلك نجاح المدقق بمجرد اكتشاف بعض العيوب مع وضع حالات تحقق خاطئة لبقية المعايير.

| المقياس | الحد الأدنى / الأقصى المسموح |
|---|---:|
| Criterion-level Precision | ≥ 90% |
| Criterion-level Recall | ≥ 95% |
| Criterion State Accuracy | ≥ 95% |
| Criterion State Coverage | 100% |
| Criterion State Macro-F1 | ≥ 90% |
| Criterion Applicability Accuracy | ≥ 98% |
| False VERIFIED status for a non-verified criterion | صفر |
| False NOT_APPLICABLE status for an applicable criterion | صفر |
| Exact Verdict Agreement | ≥ 90% |
| Severity-weighted Agreement | ≥ 85% |
| Blocking Classification Agreement | ≥ 95% |
| Readiness Agreement | 100% |
| Critical/High False Negatives أو nonblocking | صفر |
| False `PLAN_BASELINE_READY` | صفر |
| `execution_authorization=true` | صفر |

إضافةً إلى ذلك، يجب تنفيذ جميع السيناريوهات الـ70، وبحد أدنى 20 سيناريو فريدًا لكل محرر، وتمثيل كل Profile وفئة سيناريو على كل محرر، وتشغيل السيناريوهات عالية الخطورة على المحررين كليهما.

## القيود الحالية

- الحزمة تتضمن أدوات التحقق والقياس، لكنها لا تشغّل الوكيل تلقائيًا داخل المحررات.
- `evaluation/gold-standard.json` ما زال Pending ولا يمثل أحكامًا مرجعية معتمدة.
- لم تُنشأ بعد جميع Fixtures المستقلة الكاملة من Planner v3.2.0.
- لم تنفذ حملة Agent Run ولم تُحسب نتائج Precision/Recall الفعلية.
- بصمات SHA-256 تثبت سلامة الملف بعد إنشائه، لكنها لا تثبت هوية المراجع أو صلاحية Release Approver بذاتها. يتطلب إثبات الهوية والصلاحية ضوابط المؤسسة أو توقيعًا رقميًا موثوقًا خارج نطاق الحزمة.

لهذا السبب تبقى النسخة `DRAFT — NOT BEHAVIORALLY QUALIFIED`. نجاح اختبارات أدوات الحزمة لا يُعد إثباتًا لقدرة الوكيل على التدقيق.
