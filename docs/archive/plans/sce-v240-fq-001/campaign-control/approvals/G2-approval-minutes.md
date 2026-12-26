# محضر بوابة `G2` — جاهزية السيناريوهات والبيئات

- **الخطة:** `PLAN-SCE-V240-FQ-001` (`v1.1.0`)
- **البوابة:** `G2` — Scenario & Environment Readiness
- **التاريخ:** `2026-12-25`
- **النتيجة:** `APPROVED_WITH_LIMITATIONS` (معتمدة مع قبول القيود الموثّقة أدناه)

## 1. الأدلة والحزم التي روجعت

| المهمة / الحزمة | الحالة | الأدلة والقرارات |
| --- | --- | --- |
| `P3-01` — السيناريو `A` (Backend) | `DONE` | [ARD-P3-01.md](../../evidence/ARD-P3-01.md)، [IR-P3-fixture-review.md](../../evidence/IR-P3-fixture-review.md)، [P3-BA-partial-acceptance.md](P3-BA-partial-acceptance.md) (`BA`: `ACCEPTED`) |
| `P3-02` — السيناريو `B` (نظام المخزون) | `DONE` | [ARD-P3-02.md](../../evidence/ARD-P3-02.md)، [IR-P3-02-inventory-review.md](../../evidence/IR-P3-02-inventory-review.md)، [P3-QA-scope-deviation-approval.md](P3-QA-scope-deviation-approval.md) (`DEC-009`)، [P3-BA-partial-acceptance.md](P3-BA-partial-acceptance.md) (`BA`: `ACCEPTED_WITH_LIMITATIONS`) |
| `P3-03` — السيناريو `C` (Brownfield) | `DONE` | [ARD-P3-03.md](../../evidence/ARD-P3-03.md)، [IR-P3-fixture-review.md](../../evidence/IR-P3-fixture-review.md)، [P3-03-readonly-retest.raw.txt](../../evidence/P3-03-readonly-retest.raw.txt)، [P3-BA-partial-acceptance.md](P3-BA-partial-acceptance.md) (`BA`: `ACCEPTED`) |
| `P3-04` — بيئتا `ENV-01` و`ENV-02` | `DONE` *(بقيود مقبولة)* | [ARD-P3-04.md](../../evidence/ARD-P3-04.md)، [ENV-01-vscode.md](../../evidence/P3/ENV-01-vscode.md)، [ENV-02-antigravity.md](../../evidence/P3/ENV-02-antigravity.md) |
| مراجعة التوازي (`WAVE-005`) | `PASS` | [P3-parallel-safety-review.md](../../evidence/P3-parallel-safety-review.md) |

## 2. القيود المتبقية المقبولة صراحةً (دون تزييف نتائج `PASS`)

بموجب شرط الخروج في `P3` («اجتياز Smoke Check أو اعتماد قيد/حصر نطاق البيئة صراحةً»)، أُبقيت نتائج الفحص الجزئية كما هي دون ترقيتها إلى `PASS`، وقُبلت القيود التالية للانتقال إلى `P4`:

1. **`ENV-01` (VS Code) — `PARTIAL`:**
   - إصدار إضافة Copilot والنموذج الداخلي غير مكشوفَين (`NOT_EXPOSED`).
   - رُفضت الكتابة داخل `baseline-read-only/` (`Permission denied`)، لكن لا يثبت الفحص حصر الكتابة تقنياً عن جميع المسارات المطلقة الأخرى على نظام الملفات.
2. **`ENV-02` (Antigravity) — `PARTIAL`:**
   - رقم بناء المحرر غير مكشوف (`NOT_EXPOSED`)؛ الوكيل/النموذج الظاهر: `Antigravity / Gemini Helium (Medium)`.
   - نُفذ الفحص الحي بعد استبدال `B` على جلسة مفتوحة على `/home/osm/my-skills` (وليس على `working-runs/scenario-b` وحده)، لذا بقي البندان `1` و`8` جزئيين.
   - **إلزام تشغيلي لـ `P4`–`P6`:** عند تشغيل الاختبارات السلوكية الفعلية في Antigravity يجب فتح نافذة معزولة على مجلد السيناريو المستهدف فقط.
3. **السيناريو `B`:** بديل تحليلي بموجب `DEC-009`؛ لا يتضمن الشيفرة الفعلية لمستودعي `sales` و`accountant_integration`، ولا يمثّل اعتماد `QG-1` أو حسم قرار `MVP`.

## 3. قرارات الموقّعين

| الدور | المالك | القرار | المرجع |
| --- | --- | --- | --- |
| `QL` | مالك المشروع (`DEC-005`) | `APPROVED_WITH_LIMITATIONS` | تفويض مباشر في الجلسة (`2026-12-25`) |
| `SO` | مالك المشروع (`DEC-005`) | `APPROVED_WITH_LIMITATIONS` | تفويض مباشر في الجلسة (`2026-12-25`) |
| `QA` | مالك المشروع (`DEC-005`) | `APPROVED_WITH_LIMITATIONS` | قبول القيود المتبقية لـ `ENV-01`/`ENV-02` وتفويض الانتقال إلى `P4` |
| `IR` | جلسة المراجعة المستقلة | `CONDITIONALLY_REVIEWED` | [IR-P3-fixture-review.md](../../evidence/IR-P3-fixture-review.md) و[IR-P3-02-inventory-review.md](../../evidence/IR-P3-02-inventory-review.md) |

## 4. الأثر

- **إغلاق المرحلة `P3` وبوابة `G2` بحالة `APPROVED_WITH_LIMITATIONS`.**
- السماح ببدء المرحلة **`P4`** (`L1 — التصميم الوظيفي`) مع الالتزام بجميع القيود الموثّقة أعلاه وعدم تعميم أي قدرة غير مختبَرة.
- لا يُعدّ هذا القرار تأهيلاً سلوكياً للمنظومة أو لأي مهارة؛ تبقى `L1`–`L3` بحالة `NOT_ASSESSED` حتى تُنفّذ.
