# خطة تنفيذية لتصفية المنظومة من الزوائد والشوائب

- **معرف الخطة:** `PLAN-CLEANUP-DEBLOAT-01`
- **الإصدار:** `1.0.0`
- **الحالة:** `DRAFT_PENDING_SOLO_PLAN_COMPLETION`
- **تاريخ الإعداد:** `2026-12-24`
- **المالك:** `OSM MOHA`
- **الشرط المسبق الإلزامي:** لا يبدأ تنفيذ هذه الخطة إلا بعد **الاكتمال الكامل** لخطة [solo-engineer-ai-role-qualification](../solo-engineer-ai-role-qualification/README.md) (`PLAN-SOLO-AI-M4M5`) وتوقيع بوابة التفعيل `G6`.

---

## 1. الهدف ونطاق التصفية

تحويل المستودع `/home/osm/my-skills` من مستودع مثقل بمخلفات التطوير والخطط المتعاقبة والملفات المكررة والحزم الانتقالية إلى منظومة نظيفة ورشيقة تضم فقط:

- منظومة الأدوار النشطة (`software-construction-ecosystem/roles/`)
- العقود والسياسات والمعايير المرجعية السارية
- بيئة التشغيل (`orchestrator-runtime/`) وأدوات التحقق والـ `Adapter`
- الأدلة التشغيلية النهائية المعتمدة بعد إغلاق `PLAN-SOLO-AI-M4M5`

> **ملاحظة حاسمة:** الفحص المرجعي للمستودع كشف أن بعض المجلدات القديمة (مثل `software-construction-ecosystem/skills/` و`conformance/baseline-assessments/` و`qualification/runs/v0.8.0-baseline/`) **مرتبطة برمجيًا** بسكربتات التحقق والاختبارات. لذلك فالحذف الأعمى سيكسر الاختبارات، ويجب تنفيذ التعديلات في المرحلة `C4` قبل الحذف في `C5`.

---

## 2. ملخص تنفيذي سريع للقرارات حسب نوع الإجراء

| الفئة | الإجراء | الحجم/العدد التقريبي | مستوى المخاطرة |
| --- | --- | --- | --- |
| شوائب Git وملفات الكاش (`__pycache__`, `.pyc`, `.pytest_cache`) | **إضافة `.gitignore` + حذف + `git rm --cached`** | 36 ملفًا متتبعًا + مجلدات كاش | منخفض جدًا |
| ملفات شاردة ومكررة حرفيًا (`h.md`, `docs/plans/h/`, نسختان متطابقتان بـ `md5sum`) | **حذف مباشر** | 4 عناصر | منخفض |
| تشغيلات تأهيل وسيطة أو محجوبة (`wave-005-pilot`, `m4-m5-20261224`) | **حذف بعد حفظ الإسناد النهائي** | ~2.8–3.4 MB | منخفض |
| خطط وتقارير `v0.x` وحوكمة تعدد البشر | **أرشفة أو تعديل** | 3 خطط + ~18 تقريرًا/ملف حوكمة | منخفض–متوسط |
| ملفات مرتبطة برمجيًا (`baseline-assessments/`, `v0.8.0-baseline/`) | **تعديل السكربتات أولاً ثم حذف** | ~7.4 MB | متوسط |
| حزم قديمة مستقلة/توافقية (`skills/`, `backend-skills/`, `frontend-skills/`, `general-skills/`, `pilot-task-tracker/`) | **قرار مالك صريح (أرشفة خارجية أو حذف)** | ~6.4 MB | مرتفع (قراري) |

---

## 3. المرحلة `C0`: بوابة الجاهزية وأمان التراجع

لا تنتقل إلى `C1` قبل تحقق جميع الشروط التالية:

1. إغلاق جميع المهام المتبقية في `PLAN-SOLO-AI-M4M5` (`P3-02`, `P3-03`, `P3-04`, `P3-05`, `P4-01`, `P4-02`) وتحويل حالة الخطة من `BASELINED` إلى `COMPLETED`.
2. توثيق توقيع `OSM MOHA` على بوابة `G6` وحفظ الأدلة النهائية.
3. التحقق من أن `git status` نظيف تمامًا بعد إغلاق الخطة (أو commit/tag لحالة ما قبل التصفية).
4. إنشاء فرع مستقل ووسم مرجعي للتراجع السريع:
   ```bash
   git tag pre-cleanup-baseline
   git checkout -b chore/ecosystem-cleanup-debloat
   ```

---

## 4. المرحلة `C1`: تنظيف شوائب Git وملفات التخزين المؤقت (فوري وآمن)

### ملف يجب إنشاؤه

- **`.gitignore` (في جذر المستودع — غير موجود حاليًا!)** لمنع عودة الشوائب:
  ```gitignore
  # Python
  __pycache__/
  *.py[cod]
  *$py.class
  .pytest_cache/
  .venv/

  # IDE / OS
  .DS_Store
  *.swp
  *.swo
  ```

### ملفات ومجلدات يجب إزالتها من التتبع أو القرص

| المسار | نوع الإجراء | السبب المؤكد |
| --- | --- | --- |
| `general-skills/execution-plan-engineering-v3.0.0/execution-plan-engineering/validation/__pycache__/*.pyc` | `git rm --cached` + حذف | 4 ملفات bytecode لـ Python 3.13 متتبعة في Git |
| `software-construction-ecosystem/qualification/__pycache__/` | `git rm --cached` + حذف | ملف `adapter_cli.cpython-312.pyc` متتبع |
| `software-construction-ecosystem/qualification/tests/__pycache__/` | `git rm --cached` + حذف | ملفان متتبعان |
| `software-construction-ecosystem/validation/__pycache__/` | `git rm --cached` + حذف | 29 ملفًا متتبعًا لـ **نسختين مختلفتين** (Python 3.12 & 3.13 وpytest 9.0.2 & 9.2.0) |
| `.pytest_cache/` (في الجذر) | حذف من القرص | كاش مؤقت (40 KB) |
| `software-construction-ecosystem/.pytest_cache/` | حذف من القرص | كاش مؤقت |

> **لا تحذف `software-construction-ecosystem/.venv/`** (29 MB) إذا كنت تحتاجه لتشغيل الاختبارات محليًا؛ هو غير متتبع في Git أصلًا (`0` ملفات متتبعة) ويكفي تجاهله في `.gitignore`.

---

## 5. المرحلة `C2`: حذف الملفات الشاردة والنسخ المتطابقة حرفيًا

هذه العناصر بلا أي مراجع برمجية في `validation/` أو `orchestrator-runtime/`:

| المسار | الإجراء | الدليل / السبب |
| --- | --- | --- |
| `h.md` | **حذف** | مسودة خطة معالجة سابقة في الجذر (22 KB)، لا توجد أي إحالة إليها في `docs/` أو `validation/` |
| `software-construction-ecosystem/docs/plans/h/` | **حذف** | مجلد فارغ شارد |
| `docs/analysis/SOFTWARE_CONSTRUCTION_LEVELS_RESEARCH.md` **أو** `software-construction-ecosystem/docs/analysis/SOFTWARE_CONSTRUCTION_LEVELS_RESEARCH.md` | **حذف إحدى النسختين** (يوصى بحذف نسخة الجذر وإبقاء نسخة المنظومة) | **تطابق بايت-ببايت** (`md5: 6a69f23a4da7c84ebc43dd6ca7838558`) |
| `docs/guides/SEVEN_LEVEL_QUALITY_GATES_FRAMEWORK.md` **أو** `software-construction-ecosystem/docs/guides/SEVEN_LEVEL_QUALITY_GATES_FRAMEWORK.md` | **حذف إحدى النسختين** (يوصى بحذف نسخة الجذر وإبقاء نسخة المنظومة) | **تطابق بايت-ببايت** (`md5: 38002af699e8bf493597f621278c12af`) |
| `software-construction-ecosystem/qualification/runs/wave-005-pilot/` | **حذف** | تشغيل تجريبي وسيط (576 KB) مستبدل بـ `wave-005-p3-04-20261224/` و`wave-006-p3-05-20261224/` |
| `software-construction-ecosystem/qualification/runs/m4-m5-20261224/` | **حذف أو نقل للأرشيف** | تشغيل محجوب تاريخي (2.2 MB) للخطة المؤرشفة (`BLOCKED_NO_ADAPTER`) |
| `software-construction-ecosystem/qualification/runs/wave-005-p3-04-20261224/` | **حذف اختياري** | بعد اعتماد التشغيل الكامل النهائي في `P3-05` (`wave-006-p3-05-20261224/` أو ما بعده) |

---

## 6. المرحلة `C3`: أرشفة الوثائق والخطط التاريخية

انقل هذه الملفات إلى `docs/archive/` (أو `software-construction-ecosystem/docs/archive/`) للحفاظ على تاريخ القرارات دون تلويث المسارات النشطة:

### أ. خطط سابقة في `docs/plans/`

| المسار | الحالة الحالية | الإجراء |
| --- | --- | --- |
| `docs/archive/plans/m4-m5-conformance-and-runtime-qualification/` | `CANCELLED` (`ARCHIVED_SUPERSEDED`) | نقل إلى `docs/archive/plans/` (مع إبقاء وصلة في `README.md` إذا لزم) |
| `docs/plans/role-based-ecosystem-rebuild/` | `COMPLETED` | نقل إلى `docs/archive/plans/` |
| `docs/plans/software-construction-ecosystem-remediation/` | `IN_PROGRESS` | مراجعة أي بنود متبقية ثم النقل إلى `docs/archive/plans/` بعد التأكد من تغطيتها في الخطة الجديدة |

### ب. تقارير `v0.x` القديمة داخل `software-construction-ecosystem/docs/`

- `PACKAGE-QA-REPORT-domain-modeling-engineer-v0.2.0.md`
- `PACKAGE_QA_REPORT-v0.3.0.md` حتى `PACKAGE_QA_REPORT-v0.8.0.md` (أو حتى `v1.0.0.md` إن لم تعد مرجعية)
- `REMEDIATION_REPORT-v0.7.0.md` و`REMEDIATION_REPORT-v0.8.0.md`
- `SKL-STD-001-v1.2.0-APPLICATION-MATRIX-domain-modeling-engineer-v0.2.0.md`
- `SKL-STD-001-v1.2.0-APPLICATION-MATRIX-system-requirements-engineer-v0.2.0.md`
- `SKL-STD-001-v1.2.0-APPLICATION-MATRIX-v0.3.0.md` حتى `v0.5.0.md`
- `software-construction-ecosystem/qualification/QUALIFICATION_STATUS-v0.8.0.md` (يُستبدل بملف حالة `QUALIFICATION_STATUS.md` حديث أو يُنقل للأرشيف؛ مع تحديث إشارته إلى `v0.8.0-baseline`)

### ج. ملفات حوكمة تعدد البشر في `software-construction-ecosystem/governance/`

> لا توجد إحالات برمجية إلى هذه الملفات في `validation/` أو `orchestrator-runtime/`، لكن يُنصح بمراجعتها قبل الأرشفة/التعديل لتتوافق مع نموذج `SOLO_ENGINEER_AI_ROLE_SEPARATED`:

- `TEMPORARY-HUMAN-COMPLETION-DATA.md` (بيانات مؤقتة قديمة لنموذج تعدد البشر -> **مرشح للحذف أو الأرشفة**)
- `HUMAN_STYLE_COMPLETION_DECISION.md` (**أرشفة وتحديث الإحالة**)
- `ADOPTION-READINESS-AND-CLOSURE-PLAN-v1.1.0.md` (37 KB، خطة قديمة -> **أرشفة**)
- `TECHNICAL-REVIEW-REPORT-v1.0.0.md` و`G4-FINALIZATION-INDEX.md` (**مراجعة/أرشفة**)

---

## 7. المرحلة `C4`: الملفات التي **يجب تعديلها** لفك الارتباط البرمجي

يجب تعديل هذه الملفات قبل تنفيذ أي حذف في المرحلة `C5`:

| الملف | الأسطر المعنية | التعديل المطلوب |
| --- | --- | --- |
| `software-construction-ecosystem/validation/qualification_runner.py` | السطر `320` | تغيير القيمة الافتراضية لـ `--run-id` من `"v0.8.0-baseline"` إلى معرف التشغيل المرجعي المعتمد بعد إغلاق `P3-05` (وبعدها يمكن حذف `qualification/runs/v0.8.0-baseline/` بحجم 2.2 MB). |
| `software-construction-ecosystem/validation/skill_conformance.py` | الأسطر `459`, `534`, `767` | إذا تقرر حذف `conformance/baseline-assessments/` (5.2 MB، 87 ملفًا)، يجب إزالة الاعتماد الإلزامي عليه أو جعله اختياريًا (مع الاحتفاظ بـ `conformance/assessments/` كمصدر وحيد). |
| `software-construction-ecosystem/validation/skill_conformance.py` | الأسطر `267`, `274`, `287`, `289`, `527` | *(فقط إذا تقرر حذف `skills/` القديمة في `C5`)*: إزالة فهرسة `skills/DEPRECATION_INDEX.md` ومسارات `skills/<slug>` القديمة، وتحديث الجرد من 87 إلى العدد النشط الفعلي (72 مهارة). |
| `software-construction-ecosystem/validation/test_remediation_completion.py` | الأسطر `15–18`, `97–100` | *(فقط إذا تقرر حذف `skills/` القديمة)*: تحويل التحقق من `ROOT / "skills"` إلى `ROOT / "roles"` / خريطة الترحيل المعتمدة، وتحديث التحقق من `orchestrator-runtime/config/skill-registry.json`. |
| `software-construction-ecosystem/validation/test_remediation_completion.py` | الأسطر `84–94` | مراجعة `test_independent_evaluation_and_external_release_remain_unclaimed()` لتعكس الحالة الجديدة بعد إغلاق `P4-01` و`P4-02`. |
| `software-construction-ecosystem/validation/test_arabic_localization.py` | السطر `12` | *(فقط إذا تقرر حذف `skills/` القديمة)*: إزالة `(ROOT / "skills").glob("*/SKILL.md")` والاكتفاء بـ `(ROOT / "roles").glob("*/skills/*/SKILL.md")`. |
| `software-construction-ecosystem/orchestrator-runtime/config/skill-registry.json` | القائمة `skills` | التأكد من توافق الهويات مع `roles/`؛ ملاحظة أن `internal/registry/registry.go:469` يتحقق من البادئة النسبية `skills/` داخل كل دور فلا يُعدَّل ما لم تتغير بنية الأدوار. |
| `software-construction-ecosystem/conformance/README.md` و`qualification/README.md` | النصوص الإرشادية | تحديث المسارات بعد أرشفة/حذف المجلدات القديمة. |

---

## 8. المرحلة `C5`: قرارات التصفية الاستراتيجية (تحتاج موافقة `OSM MOHA`)

هذه المجلدات كبيرة نسبيًا أو تحمل قيمة تاريخية؛ **لا تُحذف تلقائيًا** إلا بقرار صريح لكل صف:

| المسار | الحجم | التوصية | ملاحظة |
| --- | --- | --- | --- |
| `software-construction-ecosystem/conformance/baseline-assessments/` | 5.2 MB (87 ملفًا) | **حذف بعد تعديل `skill_conformance.py`** | نسخة خط أساس مولّدة مكررة مع `conformance/assessments/` (5.1 MB) |
| `software-construction-ecosystem/qualification/runs/v0.8.0-baseline/` | 2.2 MB | **حذف بعد تعديل `qualification_runner.py:320`** | خط أساس قديم قبل تشغيل الـ Adapter الفعلي |
| `software-construction-ecosystem/skills/` | 2.7 MB (15 حزمة + `DEPRECATION_INDEX.md`) | **إبقاء معطّلة أو أرشفة خارجية** | وفق `OPEN-002` تبقى معطّلة حاليًا؛ لا تُحذف إلا بعد تنفيذ تعديلات `C4` بالكامل |
| `backend-skills/` | 1.1 MB | **نقل إلى مستودع أرشيف منفصل أو حذف** | مجموعات مهارات مستقلة سابقة لبناء المنظومة؛ لا توجد إحالات لها داخل `software-construction-ecosystem/` |
| `frontend-skills/` | 1.4 MB | **نقل إلى مستودع أرشيف منفصل أو حذف** | لا توجد إحالات لها داخل `software-construction-ecosystem/` |
| `general-skills/` | 1.1 MB | **إبقاء `execution-plan-engineering-v3.0.0` إن كانت تُستخدم، وأرشفة الباقي** | لا توجد إحالات برمجية لها داخل `software-construction-ecosystem/`، لكن `execution-plan-engineering-v3.0.0` قد تُستخدم لتوليد الخطط |
| `pilot-task-tracker/` | 100 KB | **إبقاء كمشروع تجريبي أو نقله لمستودع مستقل** | لا توجد إحالات برمجية له في `software-construction-ecosystem/` أو `solo-engineer-ai-role-qualification/` |

---

## 9. المرحلة `C6`: إعادة توليد البصمات والتحقق النهائي

بعد إنهاء المراحل المختارة (`C1`–`C5`)، نفّذ بالترتيب التالي داخل `software-construction-ecosystem/`:

1. **إعادة توليد `MANIFEST.sha256`** (220 KB حاليًا) بعد أي حذف أو تعديل داخل `software-construction-ecosystem/`.
2. **التحقق الشامل:**
   ```bash
   sha256sum -c MANIFEST.sha256
   python3 validation/validate_ecosystem.py
   python3 -m pytest validation/
   (cd orchestrator-runtime && go test -race ./...)
   ```
3. **التحقق من نظافة Git:**
   - تشغيل `git status` والتأكد من عدم ظهور ملفات `__pycache__/` أو `*.pyc` أو `.pytest_cache/`.
   - تشغيل `git diff --stat` ومراجعة كل الملفات المحذوفة والمعدلة قبل الدمج في `main`.
4. **بوابة القبول النهائية للتصفية:**
   - `TOTAL_ERRORS=0` في `validate_ecosystem.py`
   - نجاح `pytest validation/` دون إخفاقات جديدة
   - نجاح `go test -race ./...`
   - نجاح `sha256sum -c MANIFEST.sha256` بنسبة 100%
   - صفر ملفات كاش متتبعة في `git ls-files`.
