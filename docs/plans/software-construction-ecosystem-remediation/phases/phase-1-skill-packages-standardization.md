# المرحلة 1 (`P1`): توحيد حزم المهارات الـ14 وإعادة بناء `Solution Architecture`

- **الهدف:** رفع أقل الحزم نضجاً أولاً (`solution-architecture-engineer`)، ثم توحيد جميع الحزم الـ14 وفق معيار `SKL-STD-001 v1.2.0` وبناء Schema موحد لـ`Context Profiles` وفصل الملاحق الأمنية.
- **المتطلبات المغطاة:** `REQ-008`, `REQ-009`, `REQ-010`, `REQ-011`, `REQ-012`, `REQ-013`
- **الاعتماديات:** تعتمد على إغلاق `P0-02` لتثبيت المرجعية المعمارية.

---

## المهام

### `P1-01` — إعادة بناء حزمة `solution-architecture-engineer` وفق `v1.2.0` (أولوية P0)

- **المشكلة/الفجوة:** ما زالت المهارة في مستوى `Pilot v0.1.0` بـ8 ملفات فقط، وتفتقر إلى `Context Profiles`، `Evaluation Plan/Rubric`، `Source Register`، `Threat/Permission Model`، و`Ownership & Overlap Analysis` (`INT-02`, §4.3).
- **المتطلبات:** `REQ-008`
- **الاعتماديات:** `P0-02` (`TECHNICAL`)
- **خطوات التنفيذ:**
  1. إنشاء `skill-proposal.md` و`Ownership & Overlap Analysis` مع `DME/Data/API/Security/Platform`.
  2. إعادة كتابة `SKILL.md` على الهيكل المرجعي الموحد ذي الأقسام الـ19.
  3. بناء `Context Profiles` و`Rules Catalog` (`ARC-01..10+`) ببيانات وصفية كاملة (`Normative/Guidance`, `Applicability`, `Verification Method`, `Evidence`, `Owner`).
  4. إضافة `Source Register`, `Reference Loading Lifecycle`, `Threat & Permission Model`, قوالب `ArchitectureDecision`/`ArchitectureBaseline`, سيناريوهات القبول الشاملة، وخطة التقييم و`Rubric`.
  5. الإبقاء على حالة المهارة `NOT ASSESSED` في سجل المنسّق لحين اجتياز `P4`.
- **معايير القبول:** `AC-008` (اكتمال جميع مكونات حزمة `v1.2.0` واجتياز الفحص البنيوي).
- **المالك:** `Skill Owner (Solution Architecture)` | **الموجة:** `WAVE-002` (`PARALLEL_CANDIDATE`)

### `P1-02` — ترحيل وهيكلة `Context Profiles` في `domain-modeling-engineer`

- **المشكلة/الفجوة:** معرفات `DME-PROFILE-*` قديمة وممثلة نصياً وليست ملفات بيانات مهيكلة (§4.2).
- **المتطلبات:** `REQ-009`
- **الاعتماديات:** `P0-02` (`TECHNICAL`)
- **خطوات التنفيذ:**
  1. ترحيل `DME-PROFILE-*` إلى `namespace` المنظومة الموحد مع إنشاء `Alias Registry` رسمية تحفظ المعرفات القديمة وتحدد سياسة الإيقاف.
  2. تحويل Profiles إلى ملفات JSON مهيكلة قابلة للفحص الآلي.
- **معايير القبول:** `AC-009` (تطابق المعرفات المهيكلة مع سجل Alias موثق).
- **المالك:** `Skill Owner (Domain Modeling)` | **الموجة:** `WAVE-002` (`PARALLEL_CANDIDATE`)

### `P1-03` — توحيد `OpenAPI Profile` ورفع اتساق مهارات التصميم والبناء (`SRE/Data/API/BE/FE/UX`)

- **المشكلة/الفجوة:** تعارض `openapi-3-2` مع `OpenAPI 3.2.1` في `api-integration-contract-engineer` (`INT-09`)، وتباين البيانات الوصفية للقواعد ومصفوفات الدعم التقني في المهارات الست (§4.1, §4.4–4.8).
- **المتطلبات:** `REQ-010`, `REQ-011`
- **الاعتماديات:** `P0-02` (`TECHNICAL`)
- **خطوات التنفيذ:**
  1. حسم وتوحيد معرف ووصف وإصدار OpenAPI وأداة التحقق في `api-integration-contract-engineer/references/context-profiles.md`.
  2. تثبيت مصفوفات الدعم التقني الصريحة (مثل اقتصار `Backend` المعلن على `Go`، و`Frontend` على `React/TypeScript` و`Flutter/Dart`، و`Data` على قواعد البيانات العلائقية/`PostgreSQL` لحين التقييم).
  3. توحيد حقول `Rules Catalog` وإشارات التشغيل وسياسات التغيير والتعافي في المهارات الست.
- **معايير القبول:** `AC-010`, `AC-011`.
- **المالك:** `Skill Owners (Group A)` | **الموجة:** `WAVE-002` (`PARALLEL_CANDIDATE`)

### `P1-04` — رفع اتساق مهارات التكامل والجودة والأمن والمنصة والتشغيل والمنسّق

- **المشكلة/الفجوة:** تباين عمق القواعد والملفات والبيانات الوصفية في `Integration`, `QE`, `Security`, `Platform`, `Observability`, `Orchestrator` (§4.9–4.14).
- **المتطلبات:** `REQ-011`
- **الاعتماديات:** `P0-02` (`TECHNICAL`)
- **خطوات التنفيذ:**
  1. توحيد `Rules Catalog` والبيانات الوصفية وسياسات التغيير والتعافي والحدود التشغيلية للمهارات الست.
  2. إبقاء `Registry` الافتراضي في `software-construction-orchestrator` معطلاً (`disabled / NOT ASSESSED`) لحين إغلاق `P4` و`P5`.
- **معايير القبول:** `AC-032`.
- **المالك:** `Skill Owners (Group B)` | **الموجة:** `WAVE-002` (`PARALLEL_CANDIDATE`)

### `P1-05` — إنشاء Schema موحد وRegistry ومصفوفة توافق لـ`Context Profiles`

- **المشكلة/الفجوة:** تشتت `Profiles` بين JSON في SRE ونصوص/جداول غير موحدة في بقية المهارات (§5.4).
- **المتطلبات:** `REQ-012`
- **الاعتماديات:** `P1-01`, `P1-02`, `P1-03`, `P1-04` (`DATA`)
- **خطوات التنفيذ:**
  1. تصميم `contracts/context-profile.schema.json` و`contracts/profile-resolution-record.schema.json`.
  2. بناء `Registry` موحد ومصفوفة توافق (`Supported / Conditional / Unsupported / Not Assessed`) وقواعد `conflict detection` و`precedence`.
- **معايير القبول:** `AC-012`.
- **المالك:** `Standard Owner / Integration Owner` | **الموجة:** `WAVE-003` (`SEQUENTIAL_REQUIRED`)

### `P1-06` — فصل السياسة الأمنية المشتركة وبناء `Threat Appendix` لكل مهارة

- **المشكلة/الفجوة:** تكرار ملفات `Threat/Permission Model` والسيناريوهات العامة الـ12 حرفياً عبر المهارات مما يسبب خطر الانجراف ويخفي ضعف التغطية التخصصية (§5.6).
- **المتطلبات:** `REQ-013`
- **الاعتماديات:** `P1-01`, `P1-03`, `P1-04` (`SECURITY`)
- **خطوات التنفيذ:**
  1. استخراج السياسة الأساسية المشتركة إلى `standards/SHARED-THREAT-AND-PERMISSION-POLICY.md` بإصدار واضح.
  2. إنشاء `security/threat-appendix.md` ومصفوفة اختبارات مجال خاصة لكل مهارة من المهارات الـ14.
- **معايير القبول:** `AC-013`.
- **المالك:** `Security Reviewer` | **الموجة:** `WAVE-004` (`PARALLEL_CONDITIONAL`)
