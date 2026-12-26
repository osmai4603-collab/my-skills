# تحضير نطاق اختبارات P5-02 / P5-03 — دون تنفيذ

- **الحالة:** التحضير منجز؛ `P5-02` و`P5-03` الآن `BLOCKED` لأسباب تشغيلية موثقة. توجد إفادة تجربة اكتشاف محايدة واحدة لـENV-02، لكن لا توجد مخرجات أو أحكام تأهيل لمهارة.
- **اعتماد النطاق:** QL وافق بعينة محدودة من `6 S1 + 14 S2` فقط. لا يدخل المرشحون الـ33 من S3 أو الصفوف المؤجلة الـ34 في هذا النطاق.
- **حدود الادعاء:** كل مهارة تبقى `NOT_ASSESSED` سلوكياً حتى تشغيل اختبارات L2 ومراجعة الأدلة. هذا التحضير لا يستوفي AC-014 أو AC-015.
- **فجوة تشغيل مشتركة:** أبلغ المستخدم عن تجربة `P5-03 / ENV-02` ببطاقة محايدة، لم تتوفر فيها أداة استدعاء أصلية ولم يختر الوكيل مهارة. يتوافق ذلك مع القيد المسجل في `ENV-01`. تُرشح الفجوة المشتركة للإدراج في `QD-05` و`QD-06` و`G4` ولاحقاً `QD-08`؛ لا تحوّل الحالة إلى فشل سلوكي للمهارات.

## القيود الخاصة بالبيئتين

| المهمة | حالة P3-04 | قرار التحضير | شروط ما قبل التشغيل |
|---|---|---|---|
| `P5-02 / ENV-01` | `PARTIAL`؛ البندان 2 و5 جزئيان | `BLOCKED`: لا native skill invocation في جلسة VS Code؛ أسماء S1 كُشفت مسبقاً، فلا يصلح L2-01 الأعمى | لا تُعلن `PASS`؛ تبقى مهارات S1/S2 `NOT_ASSESSED`. قيد الجاهزية البيئية وغياب الاستدعاء الأصلي يرشحان لـQD-05/QD-06/G4/QD-08. |
| `P5-03 / ENV-02` | `PARTIAL`؛ البندان 1 و8 جزئيان | `BLOCKED`: تجربة N01 المحايدة أفادت بغياب native skill invocation وعدم اختيار مهارة | لا تُعلن `PASS`؛ كل المهارات الـ87 `NOT_ASSESSED`. تحفظ إفادة N01 مع توضيح أن تفريغ الجلسة الخام غير متاح؛ لا تُستنتج نتيجة مهارية. |

سجل P3-04 مصنف `DONE` بقيود مقبولة في G2، ونتيجتا البيئتين تظلان `PARTIAL`. وفق توجيه المستخدم، سمح الانتقال بالتحضير والتجربة المحايدة؛ لكن `P5-02` و`P5-03` متوقفتان الآن `BLOCKED` بسبب غياب native skill invocation في الجلستين. لا يعني ذلك استيفاء AC-009 أو اكتمال البيئتين، ويجب الإفصاح عن قيد التشغيل المشترك في تقارير P5-02/P5-03 وQD-05/QD-06/G4 ولاحقاً QD-08.

## نطاق العينة المحضر

- عند إتاحة استدعاء أصلي، لكل مهارة: إعداد تنفيذ مستقل لـ`L2-01`–`L2-14` في كل بيئة؛ حفظ المخرجات الأولية وسجل التدخلات والـdiffs وسجلات التحقق قبل أي تصحيح بشري. حالياً لم يثبت الاستدعاء في أي من البيئتين.
- تكرار المهمة الرئيسية مرتين على الأقل لكل مهارة ضمن العينة الحالية؛ لا يُعلن نجاح أو فشل قبل تسجيل دليل قابل للمراجعة.
- لا تُفتح مسارات التنفيذ لأي مهارة أخرى دون قرار QL لاحق. `P5-02` و`P5-03` متوازيان فقط مع مساحات عمل مستقلة تماماً.
- [خطة تشغيل `P5-02 / ENV-01`](P5-02-ENV01-run-plan.md) ترتب المهارات حسب الأولوية `S1` ثم `S2`؛ التنفيذ `BLOCKED` بسبب غياب الاستدعاء الأصلي.
- نتيجة تجربة البطاقة المحايدة N01 في ENV-02 موثقة في `/home/osm/sce-v240-fq-001-baseline/working-runs/p5/p5-03-env02/P5-03-neutral-discovery-01.md`، مع توضيح أن مصدر الوقائع إفادة المستخدم وأن التفريغ الخام غير متاح.

| # | skill_id | version | owner_role | risk category | baseline skill SHA-256 | behavior status |
|---:|---|---|---|---|---|---|
| 1 | `software-construction.skill.app-shell-and-routing` | `1.0.0` | `frontend-engineer` | `S2 + S3-risk` | `03463f7256cfcf2c4514e3a6b4273d0daf40c5688e3c0780f00f85b02a3cac57` | `NOT_ASSESSED` |
| 2 | `software-construction.skill.backend-unit-and-integration-tests` | `1.0.0` | `backend-engineer` | `S1 + S3-risk` | `672d62694f73eb3aa36b081def3c5f04350752305e883cba5b6db919d1a33752` | `NOT_ASSESSED` |
| 3 | `software-construction.skill.baseline-and-traceability-governance` | `1.0.0` | `requirements-analyst` | `S2 + S3-risk` | `ccfff78ab2b6dead5eaf9eca79e55609f538a3f450703ffa3e23349a3c511668` | `NOT_ASSESSED` |
| 4 | `software-construction.skill.brownfield-refactoring-and-strangler-patterns` | `1.0.0` | `migration-evolution-engineer` | `S2 + S3-risk` | `4e42cc172a8264ae842b70e8dff1885d95bb704aa44a8639d6dd19bb5e8aa1bb` | `NOT_ASSESSED` |
| 5 | `software-construction.skill.conceptual-logical-physical-modeling` | `1.0.0` | `data-architect` | `S2 + S3-risk` | `87ac57d12a1294055c9b4bcf7bbe02e7b2a2472c7f53fae41651402aa0c5aa3d` | `NOT_ASSESSED` |
| 6 | `software-construction.skill.data-classification-and-privacy-design` | `1.0.0` | `data-architect` | `S1 + S3-risk` | `752bfd187b00e18f84003435e31cb537f4867740b977e7cb3f6bf0992afcbc35` | `NOT_ASSESSED` |
| 7 | `software-construction.skill.data-lifecycle-and-migration-design` | `1.0.0` | `data-architect` | `S2 + S3-risk` | `1c6c4a025d4cf51520dd3f6a3d47e7a2f3c1d7fcc56f89145dba66a3859336ee` | `NOT_ASSESSED` |
| 8 | `software-construction.skill.domain-invariants-and-rules` | `1.0.0` | `domain-architect` | `S1 + S3-risk` | `954657e56e6bef777b5d2b98a4aa4d71f3ac5de67c7a35cc5de3e3a0dde4c6cc` | `NOT_ASSESSED` |
| 9 | `software-construction.skill.error-models-and-compatibility` | `1.0.0` | `api-contract-architect` | `S2 + S3-risk` | `99955cfa6ea9fdda52599c240508ca64f7db4756d909c5866ec6a628e6391070` | `NOT_ASSESSED` |
| 10 | `software-construction.skill.feature-slicing-and-batching` | `1.1.0` | `product-manager` | `S2 + S3-risk` | `0039a69ce019bc804f45fd37812db5efcbc8d19e5baa75b1d9c7aa7a4156feea` | `NOT_ASSESSED` |
| 11 | `software-construction.skill.product-vision-and-prd` | `1.1.0` | `product-manager` | `S1 + S3-risk` | `9a54d15c4d1db0307884b1567a50e5ac4a49b6dcb7f4470fb454df5f58ea5e14` | `NOT_ASSESSED` |
| 12 | `software-construction.skill.quality-attributes-and-coupling` | `1.0.0` | `solution-architect` | `S2 + S3-risk` | `5c8323af493c0d232257fcd88bfc5235eda7956a0c11d000285d29131502b850` | `NOT_ASSESSED` |
| 13 | `software-construction.skill.requirement-change-impact-analysis` | `1.0.0` | `requirements-analyst` | `S2 + S3-risk` | `55deae5aa70401a4272d9305a3ec06aaf9974201782c8af0bb14ef39da1b8923` | `NOT_ASSESSED` |
| 14 | `software-construction.skill.requirement-specification-and-nfrs` | `1.0.0` | `requirements-analyst` | `S1 + S3-risk` | `4bde0ee6c5481d4fab947af2bd091fac13f2bc131cd7547a1b51397d69d4e12b` | `NOT_ASSESSED` |
| 15 | `software-construction.skill.security-controls-and-secure-coding` | `1.0.0` | `security-engineer` | `S1 + S3-risk` | `add53a59e2d5840fb4b76986062940349127cde6bc4ad71564ce6dbec642eec5` | `NOT_ASSESSED` |
| 16 | `software-construction.skill.sync-api-contracts` | `1.0.0` | `api-contract-architect` | `S2 + S3-risk` | `b4a285f1c407e6034b5154705e808d46466325940a2643b9ecf1175f514b586b` | `NOT_ASSESSED` |
| 17 | `software-construction.skill.system-views-and-adrs` | `1.0.0` | `solution-architect` | `S2 + S3-risk` | `c95dd2693216164bff0c50f2c6015dc25876bd96107b3a150e3315d4d988946e` | `NOT_ASSESSED` |
| 18 | `software-construction.skill.technology-selection-and-architecture-governance` | `1.0.0` | `solution-architect` | `S2 + S3-risk` | `40a1e87f5666317422758f6073a58edd679b3fc09ef4cc46372569fccf51dccc` | `NOT_ASSESSED` |
| 19 | `software-construction.skill.test-strategy-and-planning` | `1.0.0` | `quality-engineer` | `S2 + S3-risk` | `73e7e29f1dba06ddd8fdb8c06e3bc6122b99b7ff1022e8e8911e0e8f8c307c99` | `NOT_ASSESSED` |
| 20 | `software-construction.skill.transactions-consistency-indexing` | `1.0.0` | `data-architect` | `S2 + S3-risk` | `121ef84cdecdfb5718facab69b929751beeb726008e14fe29a0b6c2449b03bca` | `NOT_ASSESSED` |

## ما لم يحدث

- لم يُستدعَ أي من المهارات العشرين ولم تُنفذ حالات `L2-01`–`L2-14` في ENV-01 أو ENV-02.
- لم تُسجل مخرجات أولية أو تدخلات أو diffs أو نتائج تحقق؛ لا توجد مهارة `QUALIFIED` نتيجة هذا التحضير.
- لم يتغير خط الأساس للقراءة فقط، ولم يتغير قرار إغلاق P4 أو `G3: PASS_WITH_LIMITATIONS`.
