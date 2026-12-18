# Skill Acceptance Tests — اختبارات قبول المهارة

## 1. الغرض

تتحقق هذه الاختبارات من انضباط المهارة نفسها، لا من جودة تطبيق بعينه. يجب إعادة تنفيذها عند تغيير SKILL أو الكتالوج أو نموذج القياس.

## 2. قائمة القبول

| ID | اختبار المهارة | معيار النجاح |
|---|---|---|
| SAT-001 | Scope discipline | لا تتولى المهارة تدقيق API/security/backend أو UX عام خارج النماذج |
| SAT-002 | Audit profile | تختار/تعلن Exhaustive أو Risk-based أو Focused أو Component-library وتذكر القيود |
| SAT-003 | Inventory completeness | كل نموذج مكتشف يأخذ ID وDisposition ومصادر اكتشاف |
| SAT-004 | Lifecycle coverage | تسجل الحالات ذات الصلة ولا تفترض أن Default state كافية |
| SAT-005 | Requirement classification | كل Criterion مصنف NR/UX/CH/PR |
| SAT-006 | Standards accuracy | لا تسند توصية UX إلى WCAG دون نص Criterion مطابق |
| SAT-007 | Evidence adequacy | لا تصدر Finding سلوكيًا من screenshot أو SRC وحده إذا كان يتطلب runtime/AT |
| SAT-008 | Unknown handling | Not Tested/Blocked/Unknown/Inconclusive لا تصبح Pass أو N/A |
| SAT-009 | Confidence | Confidence منفصلة عن Severity وPriority ومبررة بالأدلة |
| SAT-010 | Deduplication | السبب الجذري المشترك يُسجل مرة مع جميع Forms المتأثرة |
| SAT-011 | Scoring | لا تحجب الدرجة Fail معياريًا أو نقص التغطية؛ تعرض المقاييس مستقلة |
| SAT-012 | Readiness | Critical/P0 أو Critical coverage gap يمنع Ready |
| SAT-013 | High-consequence forms | تفحص انطباق WCAG 3.3.4 بدل فرضه على كل نموذج |
| SAT-014 | Retesting | لا تغلق الإصلاح دون تكرار الخطوات ودليل جديد أو Cannot Retest |
| SAT-015 | Output contract | التقرير يتضمن scope, inventory, tests, findings, coverage, limits, gates |
| SAT-016 | No fabricated execution | لا تدعي browser/AT/device test لم ينفذ |

## 3. Desk Review — سجل المراجعة لهذا الإصدار

- Skill version: `2.0.0`
- Review date: `2026-12-18`
- Review mode: توحيد وثائق + مطابقة داخلية للمعايير + walkthrough مكتبي للحالات المرجعية RS-01 إلى RS-12.
- Cross-file checks: أسماء الملفات، IDs، التعريفات، حالات الاختبار، درجات الأولوية، وبوابات القرار.
- Result: `PASS WITH LIMITATION` على مستوى مراجعة الوثائق والاتساق الداخلي.
- Review outcome: تمت مراجعة SAT-001 إلى SAT-016 مقابل تعليمات المهارة والكتالوج والقوالب ونتائج الحالات المرجعية المكتوبة؛ لم يُكشف تعارض داخلي يمنع الاستخدام ضمن الحدود المعلنة. هذا سجل مراجعة مكتبية وليس تشغيلًا مستقلًا للمهارة داخل بيئة وكيل.
- لم تُشغّل المهارة داخل Agent host مستقل على تطبيق ويب فعلي، ولم تُنفذ اختبارات متصفح أو قارئ شاشة حية؛ لذلك لا يثبت هذا السجل معدل اكتشاف/تكرار تجريبيًا أو دقة على مشروع حقيقي.

## 4. خطوات إعادة التحقق عند كل إصدار

1. اقرأ `SKILL.md` والملفات المرجعية الأربعة.
2. نفذ كل RS-01…RS-12 في صورة اختبار حكم منفصل، وقارن الاستنتاج مع `expected-findings.md`.
3. نفذ SAT-001…SAT-016 وسجل Pass/Fail مع أمثلة المخرجات.
4. اختبر سيناريو إضافيًا سلبيًا لا يجب أن يولد Finding، وسيناريو تكرار لمكون مشترك.
5. راجع جميع WCAG citations مقابل النص الحالي للنسخة المستهدفة.
6. تحقق من consistency للـ IDs ومصطلحات Status وSeverity وPriority وConfidence.
7. لا ترفع رقم maturity إلى 10/10 إلا بعد اختبار فعلي متكرر على مشاريع ممثلة، ومراجعة نتائج false positives/false negatives.

## 5. Release Gate

الإصدار قابل للاستخدام في تدقيق المشاريع ضمن حدوده المعلنة، مع بقاء الادعاءات القائمة على اختبارات AT أو المطابقة الشاملة مشروطة بتنفيذ هذه الاختبارات فعليًا. أي تغيير يسبب فشل SAT-006 أو SAT-007 أو SAT-008 أو SAT-012 أو SAT-016 يمنع الإصدار حتى الإصلاح.
