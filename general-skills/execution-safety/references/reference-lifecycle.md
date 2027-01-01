# سجل دورة حياة المراجع (`Reference Lifecycle Register`)

- **Skill:** `execution-safety@5.0.0`
- **Standard:** `SKL-STD-001 v1.2.0` (Sections 10.5 & 37)

| Reference ID / File | Purpose | Version | Status | Authority Level | Owner | Notes / Fallback if Missing |
|---|---|---|---|---|---|---|
| `SKL-STD-001` (external repo ref) | المعيار المرجعي العام لبناء المهارات | `1.2.0` | `Active` | Engineering Reference | Repository Governance | لا يُعدل تلقائياً؛ عند التحديث يُجرى تحليل أثر |
| `SCE-SKL-SEP-001` (external repo ref) | مواصفة فصل Runtime عن Development والتأهيل | `1.0.0` | `Draft — Proposed` | Proposed Companion Spec | Repository Governance | لا يدّعي اعتماداً رسمياً قبل قرار الجهة المخولة |
| `shared/CONTRACT-REGISTRY-v5.0.0.json` | فهرس إصدارات العقود الحالية | `1.0.0` | `Active` | Normative (Local) | `execution-safety` | `BLOCK` التحقق من العقود عند غيابه |
| `shared/SECURITY-ASSURANCE-PROFILE-v5.0.0.md` | ضوابط ضمان السلامة لمستويات `HIGH`/`CRITICAL` | `5.0.0` | `Active` | Normative (Local) | Shared Suite Contract | `BLOCK` ادعاء `HIGH` assurance عند غيابه |
| `shared/AGENT-HOST-INTEGRATION-PROTOCOL-v5.0.0.md` | بروتوكول التكامل والتنسيق مع المضيف | `5.0.0` | `Active` | Normative (Local) | Shared Suite Contract | تقييد الادعاءات عند غيابه |
| `references/profile-resolution-policy.md` | سياسة حل وتركيب السياقات | `1.0.0` | `Active` | Normative (Local) | `execution-safety` | تسجيل `not_determined` والتوقف قبل التعديل |
| `contracts/profile-resolution.schema.json` | مخطط سجل `Profile Resolution` | `1.0.0` | `Active` | Normative (Local) | `execution-safety` | فشل التحقق الهيكلي للسجل |
| `contracts/schemas/execution-record.schema.json` | مخطط سجل التنفيذ الحالي | `1.0.0` | `Active` | Normative (Local) | `execution-safety` | `BLOCK` تسليم سجل التنفيذ |
| `contracts/security-assurance-record.schema.json` | مخطط سجل ضمان السلامة | `1.0.0` | `Active` | Normative (Local) | `execution-safety` | `BLOCK` ادعاء ضمان السلامة |
| `specifications/TCA-SPEC-001-reference-v1.0.0.md` | مرجع مواصفة TCA | `1.0.0` | `Active` | Reference | `execution-safety` | يُستخدم في مسار TCA Intake فقط |
| `specifications/TCA-ADDENDUM-001-v1.0.0.md` | ملحق مواصفة TCA | `1.0.0` | `Active` | Reference | `execution-safety` | يُستخدم في مسار TCA Intake فقط |
| `shared/legacy/CONTRACT-REGISTRY-v4.9.0.json` | سجل عقود تاريخي | `4.9.0` | `Superseded` | Historical Only | `execution-safety` | مستبعد من Runtime؛ للقراءة التاريخية فقط |
