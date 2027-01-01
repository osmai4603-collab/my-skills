# سجل دورة حياة المراجع (`Reference Lifecycle Register`)

- **Skill:** `execution-plan-engineering@5.0.0`
- **Standard:** `SKL-STD-001 v1.2.0` (Sections 10.5 & 37)

## محفزات المراجعة (`Review Triggers`, §37.2)

تُراجع المراجع المرتبطة ويُجرى تحليل أثر قبل أي تعديل عند:
1. صدور إصدار جديد من `SKL-STD-001` أو `SCE-SKL-SEP-001`.
2. سحب أو استبدال عقد في `shared/CONTRACT-REGISTRY-v5.0.0.json`.
3. اكتشاف تعارض بين وثيقة مرجعية وأخرى أو فشل اختبار تكامل.
4. طلب تغيير جوهري في نطاق المهارة أو مستويات الضمان الأمني.

## سجل المراجع

| Reference ID / File | Purpose | Version | Status | Authority Level | Owner | Source URI / Location | Last Review | Next Review | Linked Rules / Notes | Fallback if Missing |
|---|---|---|---|---|---|---|---|---|---|---|
| `SKL-STD-001` | المعيار المرجعي العام لبناء المهارات | `1.2.0` | `Active` | Engineering Reference | Repository Governance | `docs/guides/SKL-STD-001-v1.2.0.md` | `2027-01-01` | On release | جميع قواعد الحوكمة | لا يُعدل تلقائياً؛ تحليل أثر عند التحديث |
| `SCE-SKL-SEP-001` | مواصفة فصل Runtime عن Development والتأهيل | `1.0.0` | `Draft — Proposed` | Proposed Companion Spec | Repository Governance | External repo spec | `2027-01-01` | On approval | `EPE-R020` | لا يدّعي اعتماداً رسمياً قبل قرار الجهة المخولة |
| `shared/CONTRACT-REGISTRY-v5.0.0.json` | فهرس إصدارات العقود الحالية ومساراتها | `1.0.0` | `Active` | Normative (Local) | `execution-plan-engineering` | Local skill root | `2027-01-01` | On contract change | `EPE-R014` | `BLOCK` إصدار خط أساس أو تسليم |
| `shared/SECURITY-ASSURANCE-PROFILE-v5.0.0.md` | ضوابط ضمان السلامة لمستويات `HIGH`/`CRITICAL` | `5.0.0` | `Active` | Normative (Local) | Shared Suite Contract | Local skill root | `2027-01-01` | On policy change | `EPE-R018`, `EPE-R019` | `BLOCK` ادعاء `HIGH` assurance |
| `shared/AGENT-HOST-INTEGRATION-PROTOCOL-v5.0.0.md` | بروتوكول التكامل والتنسيق مع المضيف | `5.0.0` | `Active` | Normative (Local) | Shared Suite Contract | Local skill root | `2027-01-01` | On protocol change | `EPE-R018` | تقييد الادعاءات والتسلسل |
| `references/rules-catalog.md` | كتالوج القواعد المنظم | `1.0.0` | `Active` | Normative (Local) | `execution-plan-engineering` | Local skill root | `2027-01-01` | On rule change | `EPE-R001`–`EPE-R020` | `BLOCK` التحقق من امتثال القواعد |
| `references/profile-resolution-policy.md` | سياسة حل وتركيب السياقات | `1.0.0` | `Active` | Normative (Local) | `execution-plan-engineering` | Local skill root | `2027-01-01` | On profile change | `SKL-STD-001 §34` | تسجيل `not_determined` وعدم افتراض Profile |
| `contracts/profile-resolution.schema.json` | مخطط سجل `Profile Resolution` | `1.0.0` | `Active` | Normative (Local) | `execution-plan-engineering` | Local skill root | `2027-01-01` | On schema change | `SKL-STD-001 §34` | فشل التحقق الهيكلي للسجل |
| `contracts/referral-record.schema.json` | مخطط سجل `Referral / Handoff` | `1.0.0` | `Active` | Normative (Local) | `execution-plan-engineering` | Local skill root | `2027-01-01` | On schema change | `SKL-STD-001 §16.3` | فشل التحقق الهيكلي للإحالة |
| `security/threat-and-permission-model.md` | نموذج التهديد وسياسة الصلاحيات | `1.0.0` | `Review Required` | Normative (Draft Review) | `execution-plan-engineering` | Local skill root | `2027-01-01` | Before `G4/G6` | `SKL-STD-001 §33` | منع ادعاء اجتياز `Security Review` |
| `templates/execution-plan.schema.json` | مخطط `plan-manifest` الحالي | `2.0.0` | `Active` | Normative (Local) | `execution-plan-engineering` | Local skill root | `2027-01-01` | On schema change | `EPE-R014`, `EPE-R016` | `BLOCK` اعتماد الخطة |
| `templates/handoff-contract.schema.json` | مخطط `inter-skill-handoff` الحالي | `3.0.0` | `Active` | Normative (Local) | `execution-plan-engineering` | Local skill root | `2027-01-01` | On schema change | `EPE-R014`, `EPE-R019` | `BLOCK` التسليم إلى التنفيذ |
| `templates/risk-assessment-matrix.md` | مرجع مصفوفة تقييم المخاطر | `5.0.0` | `Active` | Normative (Local) | Shared Suite Contract | Local skill root | `2027-01-01` | On policy change | `PG7` | عدم قبول `READY/HANDOFF` بدون مرجع مخاطر |
| `shared/legacy/CONTRACT-REGISTRY-v4.9.0.json` | سجل عقود تاريخي | `4.9.0` | `Superseded` | Historical Only | `execution-plan-engineering` | Local skill root (excluded from runtime) | `2027-01-01` | N/A | للقراءة التاريخية فقط | مستبعد من Runtime |
| `templates/legacy/*` | مخططات خطط/تسليم تاريخية | `1.0.0–2.2.0` | `Superseded` | Historical / Migration | `execution-plan-engineering` | Local skill root (excluded from runtime) | `2027-01-01` | N/A | للترحيل فقط | مستبعد من Runtime |
| `legacy-contracts/*` | عقود تاريخية `v4.6.0` / `v4.9.0` | `4.6.0–4.9.0` | `Retired` | Historical Only | `execution-plan-engineering` | Local skill root (excluded from runtime) | `2027-01-01` | N/A | لا يملك سلطة إغلاق | مستبعد من Runtime |
