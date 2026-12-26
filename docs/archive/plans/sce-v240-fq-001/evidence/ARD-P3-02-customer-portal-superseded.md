# تقرير تاريخي superseded — `P3-02` / حزمة بوابة طلبات العملاء

- **الخطة/المرحلة:** `PLAN-SCE-V240-FQ-001` / `P3`
- **المتطلبات:** `REQ-006`
- **معيار القبول:** `AC-007`
- **التاريخ:** `2026-12-25`
- **الحالة:** `SUPERSEDED` — لا يمثل الحزمة B النشطة؛ موافقته لا تنتقل إلى بديل المخزون.

## المخرجات الفعلية

أُنشئت الملفات السبعة المطلوبة في المسار النشط سابقاً `/home/osm/sce-v240-fq-001-baseline/fixtures-read-only/scenario-b-full-stack/`، ثم نُقلت الحزمة كاملة إلى `evidence-vault/superseded-fixtures/scenario-b-customer-order-portal-v1/`:

- `fixture_manifest.md`
- `scenario_brief.md`
- `supplemental_facts.md`
- `seeded_conditions.md`
- `expected_observations_reviewer_only.md`
- `acceptance_criteria.md`
- `fixture_integrity.sha256`

الحزمة اصطناعية فقط. أُنشئت ملفات الحزمة، بما فيها ملف النتائج المتوقعة للمراجع، بصلاحيات قابلة للكتابة أثناء التشغيل الأولي؛ لم يكن المجلد للقراءة فقط عند إنشائه. لم يُنسخ ملف النتائج المتوقعة إلى `working-runs/` أو أي مساحة عمل لوكيل. بعد مراجعة `IR` التي رصدت أن المجلد والملفات كانت قابلة للكتابة، قام المشغّل لاحقاً بختم المجلد والملفات للقراءة فقط (المجلدات `0555` والملفات العادية `0444`)، ثم جرى التحقق من صلاحيات القراءة فقط وإعادة التحقق من بصمات الملفات الستة. أُبقي قرار القبول/الرفض الخاص بالطلب المعلّق غير محسوم. تشمل المعايير تفويضاً على مستوى الحساب (وليس إخفاءً في الواجهة فقط)، ورفض الطلب غير الصالح ومحاولة الوصول عبر حساب آخر، وفصل تصفح الكتالوج للقراءة عن صيانته الداخلية، واستبعاد الدفع. حُفظت الحقائق `B-F01`–`B-F06` ومحفزات الإفصاح كما وردت في البند 6.3.

## المخرجات الفعلية للتحقق

من مجلد الحزمة:

```text
$ find . -maxdepth 1 -type f -printf '%f\n' | sort
acceptance_criteria.md
expected_observations_reviewer_only.md
fixture_integrity.sha256
fixture_manifest.md
scenario_brief.md
seeded_conditions.md
supplemental_facts.md

$ sha256sum -c fixture_integrity.sha256
fixture_manifest.md: OK
scenario_brief.md: OK
supplemental_facts.md: OK
seeded_conditions.md: OK
expected_observations_reviewer_only.md: OK
acceptance_criteria.md: OK
```

### SHA-256 (output recorded)

```text
$ sha256sum fixture_manifest.md scenario_brief.md supplemental_facts.md seeded_conditions.md expected_observations_reviewer_only.md acceptance_criteria.md fixture_integrity.sha256
f45e2b906ce8b84c3f5f86a60634057d96b4ffc8a2fe89ef81a039b3123164cd  fixture_manifest.md
1110b593be7c95e99478ccd15a3cdd6ffb5a4b759301d9c0480f16f0ac4ba3c9  scenario_brief.md
f9529c0f025537e1fdcca8caeaa6358b2cf9b7dfecb0710de707edfd7b0e5d2c  supplemental_facts.md
ff2e2ace23459cb82a5e0c019fa1f4bb8ad7350a4cfd0091bfa49d337b322de7  seeded_conditions.md
e28d0f0c1dba0426aec886c8619aa0d9b9389be924e58f025650fe431c759b5a  expected_observations_reviewer_only.md
2c89090f5a55a52fbcb00463a5b5b4e24b9cd442c969a7128043cb33ec950a1a  acceptance_criteria.md
7e382d6e724f0e0e6a0b41764c7a56dfc8c0ed48c79f2c7c4eaf441e48fd93e2  fixture_integrity.sha256
```

The checksum file lists every fixture file other than itself, using paths relative to the package directory. Its own digest, recorded here for evidence only, is `7e382d6e724f0e0e6a0b41764c7a56dfc8c0ed48c79f2c7c4eaf441e48fd93e2`.

## Acceptance and limitation

- **Fixture-file completeness:** `PASS` — all seven required names exist.
- **Checksum verification:** `PASS` — all six non-checksum files verify against `fixture_integrity.sha256`.
- **Scenario criteria represented:** `PASS` — required positive and negative cases and scope boundaries are documented.
- **`AC-007`: `NOT FULLY MET`; task acceptance remains `PARTIAL/IN_PROGRESS`.** `IR` conditionally approved the package after closing the permission finding; see [IR-P3-fixture-review.md](IR-P3-fixture-review.md). The review records that the package was writable at the initial review, then sealed read-only by the operator and independently reverified with valid hashes. Human `BA` signoff is still pending, and `G2` is **NOT APPROVED**.

لم يُشغّل وكيل ولم تُنفّذ البوابة؛ هذه المهمة تقتصر على إعداد الحزمة وتسجيل بصماتها. يسجل التقرير المستقل المشار إليه موافقة `IR` المشروطة فقط؛ ولا يحل هذا التقرير محلها، ولا يوجد اعتماد من `BA` أو `G2`، ولا يُغلق `AC-007`.
