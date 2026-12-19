# الخطة التنفيذية الشاملة لبناء مهارات المستويات السبعة (`software-levels/`)

**خطة بناء 7 مهارات تدقيق مستقلة متوافقة مع إطار بوابات الجودة (`SWL-QG-001`)**

| الحقل | القيمة |
|---|---|
| Document ID | `SWL-PLAN-001` |
| Version | `1.0.0` |
| Status | `Ready for Execution` |
| Date | `2026-12-20` |
| Target Directory | `/home/osm/my-skills/software-levels/` |
| Normative Basis | [SEVEN_LEVEL_QUALITY_GATES_FRAMEWORK.md](file:///home/osm/my-skills/docs/guides/SEVEN_LEVEL_QUALITY_GATES_FRAMEWORK.md) (`SWL-QG-001`) |
| Research Basis | [SOFTWARE_CONSTRUCTION_LEVELS_RESEARCH.md](file:///home/osm/my-skills/docs/analysis/SOFTWARE_CONSTRUCTION_LEVELS_RESEARCH.md) |

---

## 1. الهدف التنفيذي ونطاق العمل

بناء منظومة مهارات مستقلة داخل [software-levels/](file:///home/osm/my-skills/software-levels/) تضم **7 مهارات متخصصة ومستقلة تمامًا** — مهارة واحدة لكل مستوى وبوابة جودة (`QG-1` إلى `QG-7`) وفق وثيقة [SEVEN_LEVEL_QUALITY_GATES_FRAMEWORK.md](file:///home/osm/my-skills/docs/guides/SEVEN_LEVEL_QUALITY_GATES_FRAMEWORK.md) (`SWL-QG-001`) — بحيث:

1. تعمل كل مهارة **بشكل مستقل** لتدقيق بوابتها وإصدار حكم (`PASS` / `CONDITIONAL PASS` / `FAIL`) مع درجة نضج (`0–3`).
2. تتكامل المهارات السبع عبر **عقد حوكمة مشترك** (`SHARED_CONTRACTS.md`) يمنع التداخل بين الحدود ويعالج نقاط التقاطع في دورة الحياة (`SDLC`) مثل `SC-05` في التصميم و`OP-01/PR-05` في الإنتاج.
3. تُنتج كل مرحلة **مخرجات ملموسة وقابلة للتحقق الآلي** عبر أداة فحص الحزم (`validate_packages.py`).

```mermaid
flowchart TB
    subgraph Gov["الطبقة التأسيسية والحوكمة (Phase 0)"]
        SC["SHARED_CONTRACTS.md<br/>(Finding Contract + Maturity 0-3 + Boundary Matrix)"]
        VP["validate_packages.py<br/>(Automated Integrity & Link Checker)"]
    end
    subgraph Skills["المهارات السبع المستقلة داخل software-levels/"]
        L1["1. level-1-functional-gate (QG-1)<br/>FN-01..FN-06"]
        L2["2. level-2-architectural-gate (QG-2)<br/>AR-01..AR-06"]
        L3["3. level-3-engineering-gate (QG-3)<br/>EN-01..EN-06"]
        L4["4. level-4-technical-gate (QG-4)<br/>TC-01..TC-06"]
        L5["5. level-5-operational-gate (QG-5)<br/>OP-01..OP-06"]
        L6["6. level-6-security-gate (QG-6)<br/>SC-01..SC-06"]
        L7["7. level-7-productivity-gate (QG-7)<br/>PR-01..PR-05"]
    end
    Gov --> Skills
```

---

## 2. الهيكل القياسي لكل مهارة مستقلة (`Standard Skill Package`)

تلتزم كل مهارة من المهارات السبع داخل `software-levels/<skill-name>/` بالهيكل الموحد التالي لضمان الاستقلالية وقابلية التحميل التدريجي (`Progressive Disclosure`):

```text
software-levels/<skill-name>/
├── SKILL.md                          # هوية الوكيل، البوابة المستهدفة، حدود الملكية، سياسة التحميل، خطوات التدقيق
├── README.md                         # دليل الاستخدام السريع، المدخلات المطلوبة، المخرجات المتوقعة
├── CHANGELOG.md                      # سجل الإصدارات الدلالي
├── VERSION                           # رقم الإصدار (1.0.0)
├── references/
│   ├── reference-loading-policy.md   # قواعد التحميل التدريجي للمراجع
│   ├── criteria-catalog.md           # كتالوج الضوابط المرقمة (MUST/SHOULD) + Evidence + شروط PASS/FAIL
│   ├── maturity-rubric.md            # سلم النضج (0–3) وقواعد CONDITIONAL PASS / Waiver
│   └── official-sources.md           # فهرس المصادر الرسمية المعتمدة للبوابة
└── templates/
    ├── gate-report-template.md       # قالب تقرير البوابة المتوافق مع Canonical Finding Contract
    └── scorecard-snippet.md          # مقتطف صف البوابة المتوافق مع قالب §5 في SWL-QG-001
```

---

## 3. مراحل التنفيذ التفصيلية ومخرجاتها (`Execution Phases & Deliverables`)

### المرحلة 0: التأسيس والحوكمة المشتركة (`Foundation & Governance`)

* **الهدف:** وضع القواعد المشتركة التي تحكم جميع المهارات السبع قبل بناء أي مهارة، وتوحيد صيغة النتائج، وحساب النضج، وتوجيه الحدود.
* **المخرجات الإلزامية:**
  1. `software-levels/README.md`: خريطة المنظومة، جدول المهارات السبع، وتدفق التفعيل عبر `SDLC`.
  2. `software-levels/SHARED_CONTRACTS.md`:
     * **عقد النتيجة الموحد (`Canonical Finding Contract`):** الحقول الإلزامية (`finding_id`, `primary_skill`, `criterion_id`, `normative_level`, `verification_status`, `severity`, `evidence[]`, `remediation_plan`).
     * **قواعد التحقق والحكم:** لا يُحتسب `Not Assessed` أو `Blocked` أو `Needs Verification` كـ `PASS`؛ تطبيق قاعدة `100% MUST = PASS / CONDITIONAL PASS` و`أي إخلال بـ MUST = FAIL`.
     * **سلم النضج الموحد (`0–3`):** ربط درجات `Ad-hoc (0)`، `Defined (1)`، `Automated & Verified (2)`، `Governed & Optimized (3)` بشروط `MUST/SHOULD`.
     * **مصفوفة فصل الحدود (`Boundary Routing Matrix`):** حسم التداخلات بين البوابات (مثل: `SC-05 Threat Model` في مرحلة التصميم تُدار عبر `level-6` مع إحالة من `level-2`؛ `OP-01 Error Budget` في `level-5` مقابل `PR-05` حوكمة الإطلاق في `level-7`).
  3. `software-levels/validate_packages.py`: سكربت بايثون للتحقق من وجود جميع الملفات القياسية، صحة الروابط الداخلية، وعدم وجود مراجع مكسورة (`TOTAL_BROKEN=0`).
  4. `software-levels/templates/seven-level-scorecard-template.md`: القالب الجامع لبطاقة التقييم النهائية (`§5` من `SWL-QG-001`) لدمج تقارير المهارات السبع.

---

### المرحلة 1: مهارات التأسيس والتصميم (`QG-1` و`QG-2`)

#### المخرج 1.1: `software-levels/level-1-functional-gate/` (`QG-1: Functional Gate`)

* **توقيت التفعيل:** قبل التصميم المعماري التفصيلي أو بدء التنفيذ (`Pre-Design / Sprint Ready`).
* **تغطية الضوابط (`6 ضوابط`):**
  * `MUST (4)`: `FN-01` (اكتمال المتطلبات `Completeness`)، `FN-02` (الذرية وعدم الغموض وقابلية التحقق)، `FN-03` (معايير القبول `Given/When/Then`)، `FN-06` (الحالات الحدية وحالات الفشل الوظيفية).
  * `SHOULD (2)`: `FN-04` (حدود السياق واللغة الموحدة `DDD Bounded Contexts & Ubiquitous Language`)، `FN-05` (التتبع ثنائي الاتجاه `RTM`).
* **المصادر الرسمية في `official-sources.md`:** `ISO/IEC 25010:2023 (Functional Suitability)`، `ISO/IEC/IEEE 29148:2018`، `SWEBOK v4`، `DDD`.
* **المخرج النهائي:** حزمة كاملة (10 ملفات) تُخرج تقرير جاهزية وظيفية (`PASS / CONDITIONAL PASS / FAIL`) وتمنع كتابة الشيفرة عند فشل أي من `FN-01, FN-02, FN-03, FN-06`.

#### المخرج 1.2: `software-levels/level-2-architectural-gate/` (`QG-2: Architectural Gate`)

* **توقيت التفعيل:** قبل التنفيذ الهيكلي أو عند إضافة خدمة/مكون جديد (`Architecture Review`).
* **تغطية الضوابط (`6 ضوابط`):**
  * `MUST (4)`: `AR-01` (مخططات `C4` المستويات 1–3)، `AR-02` (سجلات القرارات المعمارية `ADRs`)، `AR-03` (سيناريوهات سمات الجودة الكمية `Quality Attribute Scenarios`)، `AR-04` (فصل حدود البيانات ومنع `Distributed Monolith`).
  * `SHOULD (2)`: `AR-05` (المفاهيم العابرة للطبقات `arc42 Cross-cutting`)، `AR-06` (مراجعة المقايضات `ATAM-lite`).
* **المصادر الرسمية في `official-sources.md`:** `ISO/IEC/IEEE 42010:2022`، `SEI/CMU (ADD/ATAM)`، `C4 Model`، `arc42`، `ISO/IEC 25010:2023`.
* **المخرج النهائي:** حزمة كاملة (10 ملفات) مع إحالة صريحة لنمذجة التهديدات (`SC-05`) إلى `level-6-security-gate`.

---

### المرحلة 2: مهارات البناء والتجهيز (`QG-3` و`QG-4`)

#### المخرج 2.1: `software-levels/level-3-engineering-gate/` (`QG-3: Engineering Gate`)

* **توقيت التفعيل:** عند كل طلب دمج (`Pull Request / CI Pipeline`).
* **تغطية الضوابط (`6 ضوابط`):**
  * `MUST (4)`: `EN-01` (الفحص الساكن و`Linting/Type-checking`)، `EN-02` (النمطية وعدم خرق الطبقات المعمارية)، `EN-03` (اختبارات وحدة وتكامل حتمية خالية من `Flaky Tests`)، `EN-05` (البناء الدفاعي ومنع ابتلاع الأخطاء `Silent Catch`).
  * `SHOULD (2)`: `EN-04` (ضبط التعقيد الدوري `Cyclomatic Complexity` وحجم الوحدات)، `EN-06` (تتبع الدين التقني وربط `TODO/FIXME` بتذاكر).
* **المصادر الرسمية في `official-sources.md`:** `SWEBOK v4`، `ISO/IEC 25010:2023 (Maintainability)`.
* **المخرج النهائي:** حزمة كاملة (10 ملفات) مهيأة لتقييم طلبات الدمج ونتائج `CI` مع فصل واضح عن فحوصات الأمن (`SC-01/SC-02`).

#### المخرج 2.2: `software-levels/level-4-technical-gate/` (`QG-4: Technical Gate`)

* **توقيت التفعيل:** قبل النشر في بيئة `Staging` والإنتاج (`Build & Provisioning Gate`).
* **تغطية الضوابط (`6 ضوابط`):**
  * `MUST (4)`: `TC-01` (فصل الإعدادات والأسرار `Externalized Config`)، `TC-02` (حزم/حاويات معيارية حتمية `Immutable Build / OCI`)، `TC-03` (الفصل الصارم بين `Build, Release, Run`)، `TC-04` (البنية التحتية كشيفرة `IaC` في `Git`).
  * `SHOULD (2)`: `TC-05` (`Stateless & Graceful Shutdown / SIGTERM`)، `TC-06` (تكافؤ البيئات `Dev/Staging/Prod Parity`).
* **المصادر الرسمية في `official-sources.md`:** `ISO/IEC/IEEE 12207`، `The Twelve-Factor App`، `CNCF Cloud Native Trail Map`.
* **المخرج النهائي:** حزمة كاملة (10 ملفات) تتحقق من قابلية التكرار والنشر الآلي في `Staging`.

---

### المرحلة 3: مهارة الأمن المستمرة (`QG-6: Security Gate`)

*ملاحظة أولوية:* تُبنى في المرحلة 3 بالتوازي أو مباشرة بعد التأسيس لأنها متداخلة مع جميع المراحل (`SC-05` في التصميم، `SC-01/02` في `PR`، و`SC-03/04/06` قبل الإنتاج).

#### المخرج 3.1: `software-levels/level-6-security-gate/` (`QG-6: Security Gate`)

* **توقيت التفعيل:** مستمرًا عبر `CI/CD` وقبل أي إصدار للإنتاج (`DevSecOps / Release Gate`).
* **تغطية الضوابط (`6 ضوابط`):**
  * `MUST (3)`: `SC-01` (فحص الأسرار `Secrets Scanning` بنتيجة 0 تسريبات)، `SC-02` (فحص الشيفرة والاعتماديات `SAST & SCA` دون `Critical/High` غير معالجة)، `SC-03` (ضوابط `OWASP ASVS Level 1/2/3`).
  * `SHOULD (3)`: `SC-04` (`SBOM` بصيغة `CycloneDX/SPDX` + إثبات `SLSA`)، `SC-05` (نمذجة التهديدات `STRIDE`)، `SC-06` (الفحص الديناميكي `DAST` / اختبار الاختراق).
* **المصادر الرسمية في `official-sources.md`:** `NIST SSDF (SP 800-218)`، `OWASP SAMM & ASVS`، `ISO/IEC 27034`، `SLSA`، `ISO/IEC 25010:2023`.
* **المخرج النهائي:** حزمة كاملة (10 ملفات) تتضمن مصفوفة استثناءات أمنية موثقة (`Waiver`) في حال وجود مخاطر مقبولة مؤقتًا.

---

### المرحلة 4: مهارات التشغيل والإنتاجية (`QG-5` و`QG-7`)

#### المخرج 4.1: `software-levels/level-5-operational-gate/` (`QG-5: Operational Gate`)

* **توقيت التفعيل:** قبل الإطلاق الأول للإنتاج (`PRR — Production Readiness Review`) ومستمرًا في التشغيل.
* **تغطية الضوابط (`6 ضوابط`):**
  * `MUST (4)`: `OP-01` (`SLIs/SLOs` و`Error Budget`)، `OP-02` (دمج إشارات الملاحظة الثلاث `Metrics, Logs, Traces` عبر `OpenTelemetry`)، `OP-03` (تنبيهات `Multi-window Burn-Rate`)، `OP-04` (آلية تراجع مختبرة `Tested Rollback` أو `Feature Flags`).
  * `SHOULD (2)`: `OP-05` (كتيبات التشغيل `Runbooks` مرتبطة بالتنبيهات)، `OP-06` (مراجعة ما بعد الحوادث دون لوم `Blameless Post-mortems`).
* **المصادر الرسمية في `official-sources.md`:** `Google SRE`، `OpenTelemetry`، `AWS Well-Architected (Operational Excellence)`.
* **المخرج النهائي:** حزمة كاملة (10 ملفات) تدعم بوابة الجاهزية التشغيلية `PRR`.

#### المخرج 4.2: `software-levels/level-7-productivity-gate/` (`QG-7: Productivity & Delivery Gate`)

* **توقيت التفعيل:** مراجعة دورية مستمرة (أسبوعية / شهرية / ربع سنوية).
* **تغطية الضوابط (`5 ضوابط`):**
  * `MUST (2)`: `PR-01` (تتبع مقاييس `DORA` الخمسة آليًا: `DF, Lead Time, FDRT, CFR, Rework Rate`)، `PR-03` (سياسة `Anti-Goodhart` لمنع تقييم الأفراد بمقاييس النشاط الخام).
  * `SHOULD (3)`: `PR-02` (قياس `Deployment Rework Rate`)، `PR-04` (قياس تجربة المطور `DevEx`: زمن `CI` والحمل المعرفي)، `PR-05` (ربط استنفاد `Error Budget` بقرارات وتيرة الإطلاق).
* **المصادر الرسمية في `official-sources.md`:** `DORA 5-Metric Model (Google Cloud)`، `SPACE Framework`، `DevEx Framework`.
* **المخرج النهائي:** حزمة كاملة (10 ملفات) تقيس صحة النظام الهندسي دون تشويه سلوكي.

---

### المرحلة 5: التكامل والتحقق الشامل (`Integration & Verification`)

* **الهدف:** التأكد من أن المهارات السبع تعمل كحزم مستقلة وكمنظومة مترابطة بدون روابط مكسورة أو فجوات معيارية.
* **المخرجات الإلزامية:**
  1. **تقرير التحقق الآلي (`Validation Report`):** تشغيل `python3 software-levels/validate_packages.py` بنتيجة `TOTAL_BROKEN=0` واكتمال 100% من الملفات القياسية (70 ملفًا للمهارات السبع + 4 ملفات حوكمة وتجميع = 74 ملفًا).
  2. **اختبار جاف (`Dry-Run Verification`):** تطبيق المهارات السبع نظريًا على مشروع تجريبي وإصدار بطاقة تقييم مجمعة باستخدام `templates/seven-level-scorecard-template.md` للتحقق من اتساق الترقيم والقرارات (`PASS / CONDITIONAL PASS / FAIL`).

---

## 4. مصفوفة المخرجات الإجمالية (`Master Deliverables Matrix`)

| المرحلة | المخرج (المسار داخل `software-levels/`) | البوابة | بنود `MUST` | بنود `SHOULD` | عدد الملفات المستهدف |
|---|---|---|---|---|---|
| **0** | `README.md`, `SHARED_CONTRACTS.md`, `validate_packages.py`, `templates/seven-level-scorecard-template.md` | حوكمة شاملة | — | — | 4 |
| **1** | `level-1-functional-gate/` | `QG-1` | 4 (`FN-01,02,03,06`) | 2 (`FN-04,05`) | 10 |
| **1** | `level-2-architectural-gate/` | `QG-2` | 4 (`AR-01,02,03,04`) | 2 (`AR-05,06`) | 10 |
| **2** | `level-3-engineering-gate/` | `QG-3` | 4 (`EN-01,02,03,05`) | 2 (`EN-04,06`) | 10 |
| **2** | `level-4-technical-gate/` | `QG-4` | 4 (`TC-01,02,03,04`) | 2 (`TC-05,06`) | 10 |
| **3** | `level-6-security-gate/` | `QG-6` | 3 (`SC-01,02,03`) | 3 (`SC-04,05,06`) | 10 |
| **4** | `level-5-operational-gate/` | `QG-5` | 4 (`OP-01,02,03,04`) | 2 (`OP-05,06`) | 10 |
| **4** | `level-7-productivity-gate/` | `QG-7` | 2 (`PR-01,03`) | 3 (`PR-02,04,05`) | 10 |
| **المجموع** | **منظومة `software-levels/` الكاملة** | **QG-1..QG-7** | **25 بند `MUST`** | **16 بند `SHOULD`** | **74 ملفًا** |

---

## 5. معايير قبول الخطة (`Definition of Done`)

تُعد الخطة مكتملة ومقبولة عند تحقق جميع الشروط التالية:

1. وجود جميع المجلدات السبع المستقلة داخل `/home/osm/my-skills/software-levels/` بالهيكل القياسي الكامل (10 ملفات لكل مهارة).
2. تطابق جميع المعرفات (`FN-01..06`, `AR-01..06`, `EN-01..06`, `TC-01..06`, `OP-01..06`, `SC-01..06`, `PR-01..05`) ومستويات الإلزام (`MUST`/`SHOULD`) 100% مع [SEVEN_LEVEL_QUALITY_GATES_FRAMEWORK.md](file:///home/osm/my-skills/docs/guides/SEVEN_LEVEL_QUALITY_GATES_FRAMEWORK.md).
3. وجود فصل واضح للحدود في `SHARED_CONTRACTS.md` يمنع ازدواجية احتساب النتائج بين البوابات المتقاطعة.
4. اجتياز أداة `python3 software-levels/validate_packages.py` بنتيجة `TOTAL_BROKEN=0` و`exit code 0`.
5. جاهزية قالب البطاقة الجامعة (`seven-level-scorecard-template.md`) لإصدار القرار النهائي (`APPROVED` / `BLOCKED`).
