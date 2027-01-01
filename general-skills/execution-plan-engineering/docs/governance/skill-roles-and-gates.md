# حوكمة المهارة والأدوار والبوابات (`Skill Roles, Gates & Exceptions`)

- **Skill:** `execution-plan-engineering@5.0.0`
- **Standard:** `SKL-STD-001 v1.2.0` (§6, §18, §21, §23, §39.4, Appendices A/B/G)
- **Overall Conformance State (§40.5):** `Partially Compliant` (`DRAFT_NOT_QUALIFIED`)

## 1. تعيين أدوار تطوير وحوكمة المهارة (`§23`)

> تُفصل هذه الأدوار عن أدوار **تنفيذ الخطة** (`Planning Engine`, `Coordinator`, `Executor`, `Verifier`, `Acceptance Owner`).

| الدور (`SKL-STD-001 §23`) | المالك الحالي | قيد الاستقلالية / الملاحظة |
|---|---|---|
| `Skill Proposer` | `UNASSIGNED` | لم يُسجّل مقترح `Skill Proposal` تاريخي منفصل داخل الحزمة |
| `Skill Architect` | `UNASSIGNED` | يلزم اعتماد `Architecture & Design Brief` (ملحق B) |
| `Domain Reviewer` | `UNASSIGNED` | يراجع صحة القواعد في `references/rules-catalog.md` |
| `Skill Implementer` | `Repository Maintainers` | نفذ التعديلات البرمجية والوثائقية |
| `QA Reviewer` | `PENDING` | يجب أن يكون مستقلاً عن `Skill Implementer` |
| `Security / Privacy Reviewer` | `PENDING` | يراجع `security/threat-and-permission-model.md` |
| `Evaluation Owner` | `PENDING` | يعتمد `development/evaluation/evaluation-plan.md` وعتبات `Q4` |
| `Ecosystem Maintainer` | `Repository Governance` | يراجع التوافق مع `execution-safety` والعقود المشتركة |
| `Operations Owner` | `PENDING` | يملك إيقاف المهارة أو تعطيل صلاحيتها عند الحوادث (`§39.4`) |
| `Governance Owner` | `Repository Governance` | يملك `SKL-STD-001` والاستثناءات والسياسات |
| `Release Approver` | `PENDING` | يجب ألا يكون المنفذ الوحيد لإصدار عالي الأثر |

## 2. حالة بوابات القبول (`G1–G6`, §18)

| Gate | الاسم | الحالة | الأدلة والقيود المفتوحة |
|---|---|---|---|
| `G1` | Architectural Approval | `CONDITIONALLY APPROVED` (فجوة توثيقية) | النمط (`Design / Specification` + `Orchestration / Workflow`) والملكية ومصفوفة التداخل موثقة؛ لكن `Skill Proposal` المنفصل غير مؤرشف. |
| `G2` | Specification Approval | `PARTIAL` / `NOT ASSESSED` رسمياً | العقود و`rules-catalog.md` و`profile-resolution-policy.md` و`threat-and-permission-model.md` موجودة، وتنتظر اعتماد `Domain` و`Security Reviewers`. |
| `G3` | Implementation Approval | `PASS` (فني محلي) | `SKILL.md`، `references/`، `contracts/`، `packaging/`، وبناء `Runtime` الحتمي مكتملة. |
| `G4` | Quality & Evaluation Verification | `NOT ASSESSED` (للإصدار) | اختبارات الفصل `5/5 PASS` وفحص `Runtime` `PASS`، لكن التأهيل المستقل `Q4` (`HOST_QUALIFIED`) غير منفذ بعد. |
| `G5` | Ecosystem & Operations Integration | `PARTIAL` | `CONTRACT-REGISTRY-v5.0.0.json` يميز الآن `standalone_path` و`path_scope`، واختبارات الحزمة الأم مؤجلة بـ`skipUnless` خارج بيئة الحزمة؛ لا يوجد رصد تشغيل فعلي موثق. |
| `G6` | Release Approval | `NOT ASSESSED` (`PENDING`) | لا يوجد قرار `Release Approver` مستقل؛ الحالة تبقى `DRAFT_NOT_QUALIFIED`. |

## 3. سياسة الاستثناءات (`§21`)

- لا تُقبل أي استثناءات لإضعاف متطلب قانوني/أمني أو كشف أسرار أو تنفيذ إجراء عالي الأثر دون تفويض.
- كل استثناء يجب أن يحمل: `exception_id`، المتطلب المستثنى، المبرر، النطاق والإصدار، المخاطر والضوابط التعويضية، المالك، تاريخ المراجعة/الانتهاء، والحالة (`requested | approved | rejected | expired | revoked`).
- **الاستثناءات المفتوحة حالياً:** لا توجد استثناءات معتمدة (`[]`).

## 4. الاستجابة للحوادث (`§39.4`)

عند وقوع حادث أمني أو تشغيلي مؤثر (مثل تسرب بيانات إلى `dist/runtime/` أو تنفيذ خارج النطاق أو تزوير أدلة):
1. يُعلّق `Operations Owner` أو `Governance Owner` استخدام الإصدار المتأثر ويعطّل نشره.
2. تُحفظ الأدلة وسجلات التشغيل (`runtime-manifest.json`, `MANIFEST.sha256`, `event journal`) مع تنقيح الأسرار.
3. يُجرى تحليل الأثر على المهارات والعقود والخطط المستهلكة، ويُوثق في `CHANGELOG.md`.
4. لا يُستأنف الإصدار إلا بعد معالجة السبب الجذري وإعادة اجتياز الفحوص والبوابات المتأثرة.
