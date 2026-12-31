# المرحلة P3: التكامل الشامل وقبول الأعمال (`L3 — End-to-End Integration & Acceptance`)

- **معرّف المرحلة:** `P3` · **الموجة:** `WAVE-003` (`SEQUENTIAL`)
- **تعتمد على:** `P2` (`WP-SCE-L2-002 ACCEPTED`)
- **حزمة العمل:** [`WP-SCE-L3-003`](../contracts/work-packages/WP-SCE-L3-003.json)
- **عقد التنفيذ:** [`EC-SCE-L3-003`](../contracts/execution/EC-SCE-L3-003.json)
- **عقد التحقق:** [`VC-SCE-L3-003`](../contracts/verification/VC-SCE-L3-003.json)

## الهدف
التحقق من تكامل المخرجات عبر تدفق استخدام عمودي حقيقي (`Vertical Slice`) من هدف الأعمال إلى الاختبار والقبول، شاملةً الحالات السلبية والحدودية، مع فصل قرار قبول المالك عن توصية المهارة.

## بوابة الموافقة الإلزامية
- **`GATE-OWNER-ACCEPTANCE`** مرتبطة بالإجراء `ACT-RECORD-ACCEPTANCE` وبسياسة `POL-SCE-OWNER-ACCEPTANCE`: لا يُسجل قبول الأعمال إلا بقرار موثق من صاحب الصلاحية (مستقل عن المنفذ).

## معايير القبول والتحقق (`AC-003`, `AC-004`)
1. **`AC-003`:** تطابق `FunctionalTraceabilityMatrix@1.0.0` مع المخطط ونجاح التدفق العمودي والحالات السلبية دون فروع حرجة مخفية.
2. **`AC-004`:** توثيق سجل `L3` وفق `editor-native-evaluation-record.schema.json` بمراجعين مستقلين اثنين على الأقل وقبول منفصل للمالك.
