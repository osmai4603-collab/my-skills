# CHANGELOG — `execution-plan-engineering`

جميع التغييرات الجوهرية في هذه المهارة تُسجل هنا وفق سياسة Semantic Versioning (`SemVer`).

## [5.0.0] — 2027-01-01 (Standards Alignment Update)

### Added
- تطبيق مواصفة الفصل `SCE-SKL-SEP-001 v1.0.0` (`packaging/file-classification.yaml`, `packaging/runtime-allowlist.yaml`, `packaging/package-contract.schema.json`, `development/build/`, `development/validation/`, `development/tests/`).
- إضافة عقد وسياسة حلّ السياقات `contracts/profile-resolution.schema.json` و`references/profile-resolution-policy.md` (`SKL-STD-001 §34` / الملحق J).
- إضافة كتالوج القواعد المنظم `references/rules-catalog.md` (`SKL-STD-001 §9.2`).
- إضافة نموذج التهديد وسياسة الصلاحيات والأدوات `security/threat-and-permission-model.md` (`SKL-STD-001 §33` / الملحق H).
- إضافة مخطط سجل الإحالة `contracts/referral-record.schema.json` (`SKL-STD-001 §16.3` / الملحق E).
- إضافة سجل أدوار المهارة وبوابات القبول `G1–G6` وسياسة الاستثناءات والاستجابة للحوادث `docs/governance/skill-roles-and-gates.md` (`SKL-STD-001 §18, §21, §23, §39.4`).
- إضافة `standalone_path` و`path_scope` في `shared/CONTRACT-REGISTRY-v5.0.0.json` وتحديث اختبارات `validation/` للتمييز النظيف بين وضع `standalone` ووضع الحزمة الأم.
- توحيد توثيق اعتمادية `cryptography>=41,<47` في `README.md` و`SKILL.md` و`packaging/file-classification.yaml`.
- إضافة سجل دورة حياة المراجع الموسّع `references/reference-lifecycle.md` (`SKL-STD-001 §10.5 & §37`).
- إضافة خطة التقييم والمعايرة `development/evaluation/evaluation-plan.md` (`SKL-STD-001 §36` / الملحق K).
- إضافة ملفات تعريف الحزمة: `VERSION`, `README.md`, `CHANGELOG.md`.
- توثيق الكلمات المعيارية (`MUST / MUST NOT / SHOULD / SHOULD NOT / MAY`) ومصفوفة تحميل المراجع وحالة التأهيل المنفصلة في `SKILL.md`.

### Changed
- توحيد المهارة بوصفها حزمة مستقلة (`deployment_mode: standalone`) متوافقة بنيةً مع `SKL-STD-001 v1.2.0`.

### Removed
- إزالة 19 ملفاً تاريخياً متقاعداً (`legacy-contracts/v4.6.0/`, `legacy-contracts/v4.9.0/`, `shared/legacy/CONTRACT-REGISTRY-v4.9.0.json`, و`templates/legacy/handoff-contract-2.2.0.schema.json`) مع إبقاء `templates/legacy/execution-plan-v1.0.0.schema.json` و`v1.1.0.schema.json` فقط لدعم التحقق والترحيل في `validation/validate_plan.py`.

### Status
- حالة الإصدار: `DRAFT_NOT_QUALIFIED` — لم تُستكمل حملة التأهيل المستقلة على مضيفين فعليين (`Q4`) أو قرار الاعتماد النهائي.
