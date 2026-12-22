# software-levels

منظومة مهارات تدقيق مستقلة لبوابات الجودة السبع (`QG-1..QG-7`) وفق إطار `SWL-QG-001`.

## ما الذي تحتويه هذه المنظومة؟

- **7 مهارات مستقلة**، مهارة واحدة لكل بوابة جودة.
- **عقد حوكمة مشترك** يمنع تداخل الحدود ويوحّد صيغة النتائج والأدلة والحكم.
- **قالب بطاقة تقييم جامعة** لدمج نتائج البوابات السبع.
- **أداة تحقق آلية** لفحص اكتمال الحزم وسلامة الروابط.

## خريطة المهارات

| # | المهارة | البوابة | التوقيت الأساسي | الضوابط (MUST/SHOULD) | المدخل الرئيسي |
|---:|---|---|---|---:|---|
| 1 | [`level-1-functional-gate/`](./level-1-functional-gate/) | QG-1 Functional | Pre-Design / Sprint Ready | 4 / 2 | [SKILL.md](./level-1-functional-gate/SKILL.md) |
| 2 | [`level-2-architectural-gate/`](./level-2-architectural-gate/) | QG-2 Architectural | Architecture Review | 4 / 2 | [SKILL.md](./level-2-architectural-gate/SKILL.md) |
| 3 | [`level-3-engineering-gate/`](./level-3-engineering-gate/) | QG-3 Engineering | PR / CI Pipeline | 4 / 2 | [SKILL.md](./level-3-engineering-gate/SKILL.md) |
| 4 | [`level-4-technical-gate/`](./level-4-technical-gate/) | QG-4 Technical | Build / Pre-Staging / Release | 4 / 2 | [SKILL.md](./level-4-technical-gate/SKILL.md) |
| 5 | [`level-5-operational-gate/`](./level-5-operational-gate/) | QG-5 Operational | PRR / Production | 4 / 2 | [SKILL.md](./level-5-operational-gate/SKILL.md) |
| 6 | [`level-6-security-gate/`](./level-6-security-gate/) | QG-6 Security | Continuous DevSecOps / Release | 3 / 3 | [SKILL.md](./level-6-security-gate/SKILL.md) |
| 7 | [`level-7-productivity-gate/`](./level-7-productivity-gate/) | QG-7 Productivity & Delivery | Weekly/Monthly/Quarterly | 2 / 3 | [SKILL.md](./level-7-productivity-gate/SKILL.md) |

## التدفق عبر دورة الحياة (SDLC)

```mermaid
flowchart LR
    P1["1. التأسيس والتصميم"] -->|"QG-1 + QG-2 + إحالة SC-05"| P2["2. البناء وPR"]
    P2 -->|"QG-3 + SC-01/SC-02"| P3["3. Staging/Release"]
    P3 -->|"QG-4 + QG-5(PRR) + QG-6"| P4["4. الإنتاج والتحسين"]
    P4 -->|"QG-7 (DORA/SPACE/DevEx)"| P1
```

| مرحلة SDLC | البوابات الأساسية | ملاحظة حدود |
|---|---|---|
| التأسيس والتصميم | QG-1, QG-2 (+ SC-05 مُحال إلى QG-6) | لا يُكتب كود قبل PASS لـ FN-01/02/03/06 |
| البناء وPR | QG-3 (+ SC-01/02 من QG-6) | نتائج الأمن تُحتسب في QG-6 فقط |
| التجهيز وما قبل الإنتاج | QG-4, QG-5 (PRR), QG-6 | QG-4 للنشر/التكرار؛ QG-5 للتشغيل |
| الإنتاج والتحسين المستمر | QG-5, QG-7 | PR-05 يملك قرار الإطلاق؛ OP-01 يملك إشارة Error Budget |

## الحوكمة المشتركة

- [SHARED_CONTRACTS.md](./SHARED_CONTRACTS.md) — عقد النتيجة الموحد، حالات التحقق، سلم النضج 0–3، مصفوفة فصل الحدود.
- [templates/seven-level-scorecard-template.md](./templates/seven-level-scorecard-template.md) — القالب الجامع للتقييم النهائي.

## التحقق الآلي

```bash
python3 software-levels/validate_packages.py
```

النتيجة المطلوبة: `TOTAL_BROKEN=0` و exit code `0`.

## القواعد الحاكمة (ملخص)

- أي إخلال ببند `MUST` = `FAIL` للبوابة.
- `PASS` = 100% من بنود `MUST` مستوفاة بالأدلة.
- `CONDITIONAL PASS` = 100% MUST مستوفاة + نقص SHOULD موثق بخطة معالجة/waiver.
- `Not Assessed` / `Blocked` / `Needs Verification` لا تُحتسب PASS.
- لا ازدواجية احتساب: كل نتيجة لها `primary_skill` واحد (انظر مصفوفة الحدود).

## المراجع المعيارية

- [SWL-QG-001 Framework](../../docs/guides/SEVEN_LEVEL_QUALITY_GATES_FRAMEWORK.md)
- [Software Construction Levels Research](../../docs/analysis/SOFTWARE_CONSTRUCTION_LEVELS_RESEARCH.md)

## SKL-STD-001 alignment

مهارات `level-1..7` مواءمة صراحةً مع `../docs/guides/SKILL_DEVELOPMENT_STANDARD.md` (`SKL-STD-001`) كنمط `Audit / Evaluation Skill`: كل `SKILL.md` يحدد الهوية/النمط، متى يُستخدم/لا يُستخدم، الملكية وحدودها، Context Profiles، المدخلات، مصدر الحقيقة للمعايير، دورة التنفيذ، قواعد الأدلة والتحقق، قواعد المخرجات/الإحالة، القيود، وأمر التحقق من الحزمة.
