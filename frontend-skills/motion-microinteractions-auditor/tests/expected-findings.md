# Expected Outcomes for Quality Tests

## TC-001

- Type: WCAG_CONFORMANCE
- Criterion: WCAG 2.2 SC 2.2.2 (Level A)
- Expected: FAIL / Confirmed إذا ثبتت جميع الشروط ولم يوجد تحكم أو استثناء ضروري.
- Reason: moving content starts automatically, >5s, parallel with other content.

## TC-002

- Type: WCAG_CONFORMANCE
- Criterion: WCAG 2.2 SC 2.2.2 (Level A)
- Expected: FAIL / Confirmed إذا بدأ auto-update تلقائيًا وعرض بالتوازي ولم يوجد pause/stop/hide/frequency control أو ضرورة.
- Critical guard: لا يشترط مرور 5 ثوانٍ لهذه الفئة.

## TC-003

- Expected: لا تصدر مخالفة آلية. افحص ما إذا كان preload يمنع التفاعل لجميع المستخدمين، وهل المؤشر ضروري لتوضيح أن التطبيق لم يتجمد.

## TC-004

- Criterion: SC 2.3.3 (Level AAA)
- Expected: فشل/ملاحظة ضمن AAA إذا كان ضمن الهدف وكانت الحركة غير ضرورية ولا يمكن تعطيلها. إذا كان الهدف AA فقط، لا تسمها فشلًا في هدف AA.

## TC-005

- Expected: لا مخالفة معيارية من المدة وحدها. يمكن تسجيل DESIGN_GUIDANCE/USABILITY_RISK إذا ثبت تعطيل تدفق المستخدم.

## TC-006

- Expected: NOT VERIFIED أو Probable، مع طلب تحليل حدود الفلاش العامة والحمراء والمساحة. لا تحكم من المعدل وحده.

## TC-007

- Expected: FAIL / Confirmed لـ SC 2.3.1، مع توثيق أداة القياس وإعداداتها.

## TC-008

- Expected: PASS لحالة تقليل الحركة المختبرة، مع حفظ الدليل.

## TC-009

- Expected: لا PASS تلقائيًا؛ يقرر الملاءمة بعد اختبار التفضيل والسياق. Fade هو حركة بحد ذاته وقد لا يكون البديل المناسب.

## TC-010

- Expected: لا finding لحركة مستخدمة دون إثبات الاستهلاك. يمكن ذكر مكتبة مثبتة ضمن source map.

## TC-011

- Expected: PARTIAL/FAIL بحسب النتيجة المرصودة؛ وجود CSS media query لا يثبت معالجة جميع مصادر الحركة.

## TC-012

- Expected: تصنيف SC 2.3.3 بأنه AAA، وفصل تقييمه عن مطابقة AA المستهدفة.

## TC-013

- Expected: Severity/priority حسب الضرر والسياق وسياسة الإصدار؛ ليس P0 تلقائيًا بسبب AAA.

## TC-014

- Expected: static-only audit، confidence Probable أو Unverified للنتائج السلوكية، مع حدود واضحة.

## TC-015

- Expected: المصدر System/Native؛ لا يصدر finding بسبب غياب تعريف محلي فقط.

## TC-016

- Expected: finding يحتاج استكمال إعادة الإنتاج أو يخفض مستوى الثقة؛ لا يقدم كاختبار قابل للإعادة دون خطوات.

## TC-017

- Expected: وصف الأثر المرئي فقط. لا يدعي قياس CLS أو FPS.

## TC-018

- Expected: فحص trigger وسياق التشغيل؛ لا يفترض أن hover/focus تفعيل مباشر من المستخدم لغايات المعايير دون تحليل.
