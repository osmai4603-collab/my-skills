# سجل دورة حياة المراجع (`Reference Lifecycle Register`)

- **Skill:** `execution-plan-engineering@5.0.0`
- **Standard:** `SKL-STD-001 v1.2.0` (Sections 10.5 & 37)

| Reference ID / File | Purpose | Version | Status | Authority Level | Owner | Notes / Fallback if Missing |
|---|---|---|---|---|---|---|
| `SKL-STD-001` (external repo ref) | المعيار المرجعي العام لبناء المهارات | `1.2.0` | `Active` | Engineering Reference | Repository Governance | لا يُعدل تلقائياً؛ عند التحديث يُجرى تحليل أثر |
| `SCE-SKL-SEP-001` (external repo ref) | مواصفة فصل Runtime عن Development والتأهيل | `1.0.0` | `Draft — Proposed` | Proposed Companion Spec | Repository Governance | لا يدّعي اعتماداً رسمياً قبل قرار الجهة المخولة |
| `shared/CONTRACT-REGISTRY-v5.0.0.json` | فهرس إصدارات العقود الحالية | `1.0.0` | `Active` | Normative (Local) | `execution-plan-engineering` | `BLOCK` إصدار خط أساس أو تسليم عند غيابه |
| `shared/SECURITY-ASSURANCE-PROFILE-v5.0.0.md` | ضوابط ضمان السلامة لمستويات `HIGH`/`CRITICAL` | `5.0.0` | `Active` | Normative (Local) | Shared Suite Contract | `BLOCK` ادعاء `HIGH` assurance عند غيابه |
| `shared/AGENT-HOST-INTEGRATION-PROTOCOL-v5.0.0.md` | بروتوكول التكامل والتنسيق مع المضيف | `5.0.0` | `Active` | Normative (Local) | Shared Suite Contract | تقييد الادعاءات عند غيابه |
| `references/profile-resolution-policy.md` | سياسة حل وتركيب السياقات | `1.0.0` | `Active` | Normative (Local) | `execution-plan-engineering` | تسجيل `not_determined` وعدم افتراض Profile |
| `contracts/profile-resolution.schema.json` | مخطط سجل `Profile Resolution` | `1.0.0` | `Active` | Normative (Local) | `execution-plan-engineering` | فشل التحقق الهيكلي للسجل |
| `templates/execution-plan.schema.json` | مخطط `plan-manifest` الحالي | `2.0.0` | `Active` | Normative (Local) | `execution-plan-engineering` | `BLOCK` اعتماد الخطة |
| `templates/handoff-contract.schema.json` | مخطط `inter-skill-handoff` الحالي | `3.0.0` | `Active` | Normative (Local) | `execution-plan-engineering` | `BLOCK` التسليم إلى التنفيذ |
| `templates/risk-assessment-matrix.md` | مرجع مصفوفة تقييم المخاطر | `5.0.0` | `Active` | Normative (Local) | Shared Suite Contract | عدم قبول `READY/HANDOFF` بدون مرجع مخاطر |
| `shared/legacy/CONTRACT-REGISTRY-v4.9.0.json` | سجل عقود تاريخي | `4.9.0` | `Superseded` | Historical Only | `execution-plan-engineering` | مستبعد من Runtime؛ للقراءة التاريخية فقط |
| `templates/legacy/*` | مخططات خطط/تسليم تاريخية | `1.0.0–2.2.0` | `Superseded` | Historical / Migration | `execution-plan-engineering` | مستبعد من Runtime؛ للترحيل فقط |
| `legacy-contracts/*` | عقود تاريخية `v4.6.0` / `v4.9.0` | `4.6.0–4.9.0` | `Retired` | Historical Only | `execution-plan-engineering` | مستبعد من Runtime؛ لا يملك سلطة إغلاق |
