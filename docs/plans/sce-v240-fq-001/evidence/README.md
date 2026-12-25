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
