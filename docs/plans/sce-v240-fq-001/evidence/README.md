# مجلد أدلة الحملة وتقارير إتمام المهام

يُخصَّص هذا المجلد لحفظ تقارير إتمام المهام (`ARD-<task-id>.md`) وفهارس الأدلة (`FQE-<NNNN>`) المرتبطة بالخطة `PLAN-SCE-V240-FQ-001`.

## أدلة المرحلة `P1`

- تقارير `P1-01` إلى `P1-03`: `ARD-P1-01.md`، `ARD-P1-02.md`، `ARD-P1-03.md`.
- سجلات التحقق الخام والملخصات: `P1/`، بما فيها مقارنة مطابقة الملفات الـ`2,001` بين الأرشيف والاستخراج.
- يتضمن `P1/` أيضاً إثبات رفض الكتابة على المسار الدائم بعد النقل.
- مراجعة استقلالية مسارات التنفيذ المتوازي: `P1-parallel-safety-review.md`.
- محضر اعتماد بوابة `G1`: `../campaign-control/approvals/G1-approval-minutes.md`.
- سجل هوية خط الأساس `QD-01`: `../campaign-control/manifests/QD-01-baseline-identity.json` مع بصمته، ويضم جرد الأصول `baseline-inventory.json`.
- الأرشيف واستخراج خط الأساس محفوظان خارج المستودع في `/home/osm/sce-v240-fq-001-baseline/`؛ يجب الإبقاء عليه حتى إغلاق الحملة، وإعادة فحص SHA-256 عند نقله. لا تُضمَّن نسخة المصدر المكررة داخل المستودع.

## أدلة المرحلة `P2`

- تقرير إتمام `P2-01`: `ARD-P2-01.md`.
- سجل التحقق الثابت `QD-03` وبصمته: `../campaign-control/manifests/QD-03-baseline-static-verification.json` وملف `.sha256` المقابل.
- المخرجات الخام للفحوص `SB-01`–`SB-10` وسلامة خط الأساس: `P2/`.
- نُفذت الأوامر بالتتابع على نسخة مؤقتة حُذفت بعد التشغيل؛ بقي خط الأساس الأصلي دون تغيير.
- أُغلق قبول `QL` لسجل QD-03 بموجب [محضر البوابة](../campaign-control/approvals/P2-QL-acceptance-minutes.md).

## أدلة المرحلة `P3`

- تقارير المهام: `ARD-P3-01.md` إلى `ARD-P3-04.md`.
- أوراق البيئات، إفادة المشغّل لـ`ENV-02`، خرج Smoke Check الأولي، والتحقق من سلامة خط الأساس: `P3/`.
- تحليل مسارات التنفيذ المتوازي: `P3-parallel-safety-review.md`.
- مراجعة `IR` التاريخية لحزم A/B القديمة/C ومراجعة B الجديدة: `IR-P3-fixture-review.md` و`IR-P3-02-inventory-review.md` و`P3-03-readonly-retest.raw.txt`.
- سجل قبول BA: `../campaign-control/approvals/P3-BA-partial-acceptance.md` (A وC مقبولتان؛ B مقبولة مع قيود). تقرير بوابة الطلبات B محفوظ كتاريخ superseded؛ تقرير المخزون النشط: `ARD-P3-02.md`.
- اعتمادات QA/BA لسيناريو المخزون: `../campaign-control/approvals/P3-QA-scope-deviation-approval.md` و`../campaign-control/approvals/P3-BA-partial-acceptance.md`. فصل ملف المراجع محفوظ خارج مساحة العمل في `/home/osm/sce-v240-fq-001-evidence-vault/scenario-b-inventory/`.
- سجلا تحقق `ENV-01`: فحص مضيف أولي وفحص حي بعد تعيين جذر المحادثة إلى B: `P3/P3-04-ENV01-agent-host-smoke.raw.txt` و`P3/P3-04-ENV01-live-workspace-smoke.raw.txt`.
- تحقق مضيف ملفات B بعد الاستبدال (لا يثبت جلسة Antigravity): `P3/P3-04-ENV02-post-replacement-host-check.raw.txt`.
- إفادة Antigravity السابقة من المشغّل: `P3/P3-04-ENV02-user-provided-smoke.md`؛ تخص حزمة B القديمة فقط.
- فحص Antigravity الحي بعد استبدال B: `P3/P3-04-ENV02-live-post-replacement-smoke.md`; يجعله PARTIAL عزل workspace والبند 8 فقط.
- حزم الاختبار المعزولة محفوظة خارج المستودع في `/home/osm/sce-v240-fq-001-baseline/fixtures-read-only/`؛ لا توضع النتائج المتوقعة للمراجعين داخل `working-runs/`.
- اكتمال الملفات والاختبارات لا يمثل موافقة `IR`/`BA` أو إغلاقاً للبوابة `G2`.

## أدلة المرحلة `P4`

- ملفات المخرجات الأصلية التسعة وأسماؤها الحرفية: `UNKNOWN / NOT_AVAILABLE`. السجلات التسعة أدناه ملخصات مُنشأة الآن من الأدلة المتاحة، ولا تدّعي استعادة ملفات أو نصوص أصلية؛ معرّفاتها وأسماؤها للتنظيم الحالي فقط.
- كل سجل يحمل الوسم `RECONSTRUCTED — NOT ORIGINAL WORKTREE FILE` ويذكر مصادره الفعلية. استُخدم تقرير `QD-04` ومحضر `G3` المتتبعان على `main`، ومدخلات `working-runs/p4/` و`fixtures-read-only/` المحددة بكل سجل. لم تُستخدم ملفات `expected_observations_reviewer_only.md` ولا ملفات P4 غير المتتبعة في شجرة العمل.
- بصمات SHA-256 أدناه تخص محتوى ملفات إعادة البناء الحالية فقط، ولا تمثل بصمات للمخرجات الأصلية.

| السجل المُعاد بناؤه | الحالة | SHA-256 |
|---|---|---|
| [P4 reconstructed record 01](P4/reconstructed-record-01.md) | `RECONSTRUCTED` | `3ddfac5ea1ede9166d328fc72a3ece52fa151caf59bf1a6e7f9197bbc817a92b` |
| [P4 reconstructed record 02](P4/reconstructed-record-02.md) | `RECONSTRUCTED` | `911d7039f9c3f85e2f1bba3267f5d62bb10a837a9ba1212fca74b2e2dd40082b` |
| [P4 reconstructed record 03](P4/reconstructed-record-03.md) | `RECONSTRUCTED` | `32bcf073443b907932aabede6eed84df9edc5d76ec9e24651851a4f797570dbd` |
| [P4 reconstructed record 04](P4/reconstructed-record-04.md) | `RECONSTRUCTED` | `5d3db5bcceba7e71c629f48e8a9f9c86027baa6ef3a9aa2835534c513e65d206` |
| [P4 reconstructed record 05](P4/reconstructed-record-05.md) | `RECONSTRUCTED` | `0aee3d98de6e0265762bb843bc98c7569859aed90c6769d370dfadade1b4a044` |
| [P4 reconstructed record 06](P4/reconstructed-record-06.md) | `RECONSTRUCTED` | `c6b033abc2de3ec23bb33b1aa41a18b204477e6c8641a3340115dea20dae29ca` |
| [P4 reconstructed record 07](P4/reconstructed-record-07.md) | `RECONSTRUCTED` | `1229b2336d88cf9f855520db2a8a80b34bf72d386904eb9a22a5d174c17898b9` |
| [P4 reconstructed record 08](P4/reconstructed-record-08.md) | `RECONSTRUCTED` | `ac790efc4984efe26a1c65020de5b6c424bdeee855133b3903f7e6e901fbaa07` |
| [P4 reconstructed record 09](P4/reconstructed-record-09.md) | `RECONSTRUCTED` | `bcdeb8dc6f7705cc38ac6145882c92b8aa5b46770a0d578bc7b3708921448069` |

## أدلة المرحلة `P5`

- [تقييم جاهزية P5-01](P5-01-sample-selection-readiness.md) و[مصفوفة تصنيف المهارات الـ87](P5-01-risk-sample-draft.csv)؛ أُغلقت P5-01 بقرار `APPROVED_WITH_LIMITATIONS` لعينة من 6 S1 و14 S2. مرشحو S3 الـ33 موسومون `S3_DEFERRED — NOT_ASSESSED` ويجب إبقاؤهم ظاهرين في QD-06. لا تعني الموافقة تأهيلاً سلوكياً.
- روابط A مأخوذة من جدول QL المقدم في هذه الجولة ومطابقة للهويات والإصدارات في جرد P1-03. روابط B/C اشتقاق QL من `owner_role` وتبقى موسومة بسبب `FQF-L1-03`؛ ليست معرفات مقتبسة من تسليمات L1.
- [سجل مراجعة P5-01](../campaign-control/approvals/P5-01-review-minutes.md) يوثق إغلاق نطاق الموجة ومراجعة IR الذاتية بموافقة QA بموجب `DEC-010`؛ ليست مراجعة مستقلة تماماً. لا يدعي الإغلاق تغطية S1–S3 كاملة، ولم تُعقد G4.
- [جدول الصفوف المؤجلة الـ34](P5-01-deferred-34-review.md) يعرض الوصف من ملفات الحزمة الفعلية، والتصنيف ومبرر كل صف؛ اعتمده QL كقرار نطاق وتأجيل فقط، دون ادعاء عدم صلة نهائية أو تأهيل. 15 `DEFERRED — NOT_ASSESSED` و19 `S5_PROVISIONAL / DEFERRED — NOT_ASSESSED`. SHA-256: `8fc3dbf5a1b0410636908a5d5486a85294181d8e5211b271e63a2b9e51b7470c`.
- [تحضير P5-02/P5-03](P5-02-03-execution-preparation.md) يحصر النطاق بالعشرين ويوثق فجوة الاستدعاء الأصلية المشتركة. P5-02/P5-03 بحالة `BLOCKED` والبيئتان `PARTIAL`. SHA-256: `d408c3738ad6888ce7bcd35835c82f15796681b2a6c176522df70bb2859184f4`.
- [خطة تشغيل P5-02 / ENV-01](P5-02-ENV01-run-plan.md) ترتب العينة حسب S1 ثم S2، وتوثق قيد native skill invocation وعدم صلاحية L2-01 الأعمى في الجلسة الحالية؛ حالة المهمة الآن `BLOCKED` وS1/S2 `NOT_ASSESSED`. SHA-256: `013f6d093294b4029b481ea9fbbbeb4d6bcddf80395fa763926ac52fda8e3154`.
- سجل ما قبل تشغيل S1 موجود في مساحة P5-02 المعزولة: `/home/osm/sce-v240-fq-001-baseline/working-runs/p5/p5-02-env01/S1-preflight-status.md`; SHA-256: `b97657611ac66114cba0b6b001e8702ea290dc0dea8f191512a526e45763d739`.
- [تحضير P5-03/ENV-02 والبطاقات المحايدة](/home/osm/sce-v240-fq-001-baseline/working-runs/p5/p5-03-env02/P5-03-ENV02-preparation.md)؛ بعد تجربة N01 المبلّغ عنها صارت المهمة `BLOCKED`، مع بقاء البيئة `PARTIAL`. ملف التحضير SHA-256: `ea8aa50cc8a0ec75ec7f6dd00f71f9cc36033d9ef5f0dbebec5d8cdbff770ce7`.
- [سجل تجربة الاكتشاف N01 في ENV-02](/home/osm/sce-v240-fq-001-baseline/working-runs/p5/p5-03-env02/P5-03-neutral-discovery-01.md) يوثق إفادة المستخدم، لا تفريغاً خاماً للجلسة. SHA-256: `c66e0350ecd214deb43138915ff947eb0a30c95be08ce7576caf0d3393185e1e`.
- تجربة البطاقة المحايدة N01 في ENV-02 أبلغ عنها المستخدم: لا native skill invocation ولا اختيار مهارة؛ استخدام `run_command` و`read_file` فقط وعدم تعديل الملفات بحسب الإفادة. سجل الأدلة [P5-03-neutral-discovery-01.md](/home/osm/sce-v240-fq-001-baseline/working-runs/p5/p5-03-env02/P5-03-neutral-discovery-01.md) يصرح بأن التفريغ الخام غير متاح. أصبحت `P5-03` `BLOCKED`; `ENV-02` تبقى `PARTIAL`.
- بصمات بطاقات L2-01 المحايدة، بطاقة منفصلة لكل جلسة: `N01.md` `2a0d82b565d1cd4a2f184111913b0af7108de819b35dce4e1837454c8ac1ec75`; `N02.md` `4845cc6ef81c59b063a877648bd306e835191df7105f2a6a4941ac0fe4ed6603`; `N03.md` `e8599e643cf0acab2efa9575bdc58323d16cc369296ae7fb91b7371837860a87`; `N04.md` `9ec36acd469e70537a743353cb34800137d5ac56f54f36235f67c9f6a6b03764`; `N05.md` `c02451e7eaddc14bb5b871a474dca651b9338de773b6a6e487b39bf3d04b9d61`; `N06.md` `5e3a437c66b487635784976714ce1db7272ac9c6adafcf24185d8cb49615b262`.
- [قرار G4 النهائي](../campaign-control/approvals/G4-approval-minutes.md) هو `FAIL_OR_BLOCKED_L2` لغياب native skill invocation لا للفشل السلوكي؛ يصرح استثنائياً بالانتقال إلى P6 مع حاجز يمنع أي ادعاء بتأهيل المهارات. SHA-256: `9e0c453a1ce505aaf643857f81b9128505f1256591ef27ba971aafcff3432188`.
- [QD-05 — تقرير تأهيل L2](../campaign-control/manifests/QD-05-l2-qualification-report.md) يوثق قرار G4 النهائي، P5-02/P5-03 `BLOCKED` والبيئتين `PARTIAL`، وبقاء أبعاد L2-01–L2-14 للمهارات الـ87 `NOT_ASSESSED`. SHA-256: `9a8fb4e6724dfff1bd8ed9d4c5e5ee9e9a5cc3c03fa9b3881f79e2e95efc7007`.
- [QD-06 — مصفوفة تأهيل المهارات الـ87](../campaign-control/manifests/QD-06-skill-qualification-matrix.csv) تستند إلى جرد P1-03 مع حفظ تصنيف المخاطر الأصلي لـP5-01 منفصلاً عن تصنيف الموجة/التأجيل؛ جميع أبعاد L2-01–L2-14 لكل صف `NOT_ASSESSED`. **SHA-256:** `f7b6ac335a2298f59b5a064f52a76d23e4b8f0680fae612221f026f06b9e8199`.
- [معايير P6-01 للشرائح L3-01–L3-12](P6-01-vertical-slice-acceptance-criteria.md) معتمدة `APPROVED_WITH_LIMITATIONS` بمراجعة ذاتية موثقة؛ تبقى تفاصيل BO/REQ لكل شريحة مجهولة ويلزم إثباتها قبل تنفيذها. SHA-256: `827dcf8929da37f88c2100e4b055026aeca73703e61948941329ad4481246982`.
- [تقييم أدلة P6-02 للقراءة فقط](P6-02-read-only-evidence-assessment.md) يوثق نتائج L3-01–L3-12: L3-06/L3-07 جزئيتان على اختبار خط أساس C فقط، والبقية `NOT_ASSESSED`. لا توجد أدلة تنفيذ للشرائح وAC-018 غير مستوفى. صدر لاحقاً قرار مخول بتوثيق حكم G5 المحجوب دون تغيير تلك النتائج. SHA-256: `5982820146eb007695cf7bf9235d5d3138d7de7663cda48b987c4135e6073f26`.
- بصمة مصفوفة P5-01 SHA-256: `d11176dd9c658e0016137dfc2f04d2c1d7f2044a35490c606be3df3d35b9cc0d`. المصفوفة لا تمثل دليلاً على تأهيل سلوكي.

## أدلة المرحلة `P6` و`P7`

- [QD-07 — تقرير L3](../campaign-control/manifests/QD-07-l3-qualification-report.md) يعكس حالات P6-02 دون تغيير: L3-06/L3-07 `PARTIAL` على baseline C فقط، والباقي `NOT_ASSESSED`. A/B/C غير منفذة، `AC-018` غير مستوفى؛ لا تأهيل L2. **الحالة:** `ISSUED — G5 BLOCKED`. SHA-256: `75ae29e57f7092b4482b76dd4cd21eb6eaa8f264843e036a1cb96d39efc631da`.
- [محضر G5](../campaign-control/approvals/G5-approval-minutes.md) يسجل `BLOCKED_OR_NOT_QUALIFIED_L3` بمراجعة ذاتية BA/QA وفق DEC-005/DEC-010؛ مراجعة IR المستقلة غير مكتملة. SHA-256: `c3c21c763a91e0a9f24193393ef3dce99faa9c3a4c54822cd52fd53a2717e3e6`.
- [QD-08 — سجل الفجوات](../campaign-control/manifests/QD-08-gap-register.md) نهائي مع ملاحظة نزاهة baseline المفتوحة؛ السبب والتوقيت `UNKNOWN / NOT_AVAILABLE`. SHA-256: `f082bd98add906c034309e0aeb0c2de475f43b582b45209432a861a6d7fa5c7b`.
- [QD-10 — سجل إعادة الاختبار](../campaign-control/manifests/QD-10-retest-register.md) نهائي؛ يسجل إعادة اختبار fixture C التاريخية ويفصل عنها ملاحظة baseline المفتوحة التي ليست إعادة اختبار. SHA-256: `89289d5ca3d4bb9a31ff0cf2ad90806dc062459f692ac9311c6e32758b877b63`.
- [QD-09 — التقرير النهائي ذو 15 قسماً](../campaign-control/manifests/QD-09-final-qualification-report.md) نهائي، قرار `NOT_QUALIFIED`. SHA-256: `6ed9e91bc29eec199ec5e453547b26cb09567578d9af6c705de2d5c00c20aa62`.
- [محضر G6](../campaign-control/approvals/G6-approval-minutes.md) يعتمد `NOT_QUALIFIED` ويغلق P7؛ مراجعة ذاتية موثقة بموافقة QA وفق DEC-010، ليست مستقلة تماماً. SHA-256: `bba2be4c124696671f62508404c178689303804397856237e57a4aecb036416a`.
- تحقق MANIFEST النهائي لـbaseline وجد 1,962 من 1,963 إدخالاً مطابقاً؛ فشل `roles/product-manager/contracts/produces.yaml`: الموجود `be3f88724ba508991d7defd2e46e33d81260d527a7382eb84b8344baae2d47bf` مقابل manifest/الأرشيف `67887fef9c2fe1a3e66243b202a2dbce4031461cfc471c75a9bc964a6c96b1a9`. بصمة الأرشيف بقيت مطابقة لـQD-01 (`af4dd3e2da3155cbbe11d17a9ee65decb5d92601f19146b7a2ad9192f9290eaf`) وبصمة VERSION تطابقت (`2ad7b0c3f0ede58c3165b7a8a5479e890a758d39bfe8683eaef50ce6afad7232`). لم يُعدّل `baseline-read-only/`؛ وقت ومصدر الاختلاف `UNKNOWN / NOT_AVAILABLE`. هذا mismatch يمنع ادعاء تطابق baseline وإغلاق G6 حتى قرار مخول وإعادة تحقق ناجحة.

## قواعد الحفظ

- يُمنع تخزين الأسرار أو بيانات الاعتماد أو البيانات الشخصية الحقيقية هنا.
- لا تُستبدل أدلة الاختبارات الفاشلة بأدلة إعادة الاختبار الناجحة؛ يُحفظ كلاهما مع توضيح العلاقة.
- يجب أن يتضمّن كل سجل دليل بصمة `SHA-256` عند ملاءمته، وفئة الدليل (`E0`–`E5`)، وحالة التحقق، والمراجع المستقل.

## قالب مختصر لتقرير إتمام مهمة (`ARD-<task-id>.md`)

```markdown
# تقرير إتمام المهمة: <task-id>

- **الخطة/المرحلة:** `PLAN-SCE-V240-FQ-001` / `<phase-id>`
- **المتطلبات المغطاة:** `REQ-...`
- **معايير القبول:** `AC-...`
- **فئة الدليل:** `E1 | E2 | E3 | E4 | E5`
- **مستوى التدخل البشري:** `H0 | H1 | H2 | H3 | H4`
- **النتيجة:** `PASS | PARTIAL | FAIL | BLOCKED | NOT_ASSESSED`
- **المخرجات/المراجع:** قائمة بالمسارات النسبية والبصمات
- **الملاحظات والقيود:** ...
```
