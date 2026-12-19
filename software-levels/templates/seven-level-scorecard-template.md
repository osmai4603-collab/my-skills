# تقييم الجاهزية عبر المستويات السبعة (Seven-Level Scorecard)

| الحقل | القيمة |
|---|---|
| اسم النظام / المشروع | `<name>` |
| النطاق / Audit Unit | `<scope>` |
| تاريخ التقييم | `YYYY-MM-DD` |
| المُقيّم / Agent | `<name/role>` |
| النطاق المستهدف | `MVP / Production Standard / Mission Critical` |
| الأساس المعياري | `SWL-QG-001` + `SWL-SHARED-001` |

## 1. الملخص التنفيذي

- **القرار النهائي:** `APPROVED / BLOCKED / CONDITIONALLY APPROVED`
- **ملخص المخاطر الحرجة:** `<bullets>`
- **القيود العامة (Not Assessed / Blocked):** `<bullets>`

## 2. بطاقة البوابات

| البوابة والمستوى | بنود MUST المستوفاة | بنود SHOULD المستوفاة | مستوى النضج (0–3) | الحكم (PASS / CONDITIONAL PASS / FAIL) | الملاحظات وخطط المعالجة |
|---|---:|---:|---:|---|---|
| QG-1: الوظيفي (`level-1-functional-gate`) | X / 4 | X / 2 | 0-3 |  |  |
| QG-2: المعماري (`level-2-architectural-gate`) | X / 4 | X / 2 | 0-3 |  |  |
| QG-3: الهندسي (`level-3-engineering-gate`) | X / 4 | X / 2 | 0-3 |  |  |
| QG-4: التقني (`level-4-technical-gate`) | X / 4 | X / 2 | 0-3 |  |  |
| QG-5: التشغيلي (`level-5-operational-gate`) | X / 4 | X / 2 | 0-3 |  |  |
| QG-6: الأمني (`level-6-security-gate`) | X / 3 | X / 3 | 0-3 |  |  |
| QG-7: الإنتاجي (`level-7-productivity-gate`) | X / 2 | X / 3 | 0-3 |  |  |

## 3. النتائج الحرجة (Critical/High)

| Finding ID | Gate | Criterion | Severity | Status | Owner | Due Date | Summary |
|---|---|---|---|---|---|---|---|
| FND-QG?-000 | QG-? | XX-00 | High | Fail |  | YYYY-MM-DD |  |

## 4. الإحالات العابرة للحدود (Boundary Referrals)

| Source Gate | Observed Issue | Primary Owner (per SHARED_CONTRACTS §7) | Related Criterion | Notes |
|---|---|---|---|---|
| QG-2 | Threat model missing | level-6-security-gate | SC-05 | Counted in QG-6 only |

## 5. الاستثناءات المعتمدة (Waivers)

| Waiver ID | Gate | Criterion | Risk Owner | Approved By | Expiry | Compensating Controls |
|---|---|---|---|---|---|---|
| WVR-QG?-000 | QG-? | XX-00 |  |  | YYYY-MM-DD |  |

## 6. القيود وثغرات التحقق

| Gate | Item | Status (Not Assessed/Blocked/Needs Verification) | Impact on Confidence | Required Action |
|---|---|---|---|---|
| QG-? |  |  |  |  |

## 7. الإجراءات التصحيحية الإلزامية قبل الانتقال

1. `<action>` — Owner: `<role>` — Due: `YYYY-MM-DD` — Blocks: `QG-?`
2.

## 8. قرار إعادة التقييم

- **Re-audit required gates:** `<QG-x, ...>`
- **Re-audit date/trigger:** `<date or condition>`
- **Sign-off:** `<name/role/date>`
