# Reference Scenarios — مجموعة السيناريوهات المرجعية

الغرض من هذه الحالات اختبار حكم المهارة واتساقها. هي Fixtures وصفية وليست نتائج تدقيق على تطبيق حقيقي. استخدم بيانات اصطناعية.

| Scenario | الوصف | المحاور المستهدفة | Test IDs |
|---|---|---|---|
| RS-01 | نموذج بسيط، تسميات وتعليمات صحيحة، تحقق أساسي صحيح | Positive control؛ عدم اختلاق عيب | TST-REF-001 |
| RS-02 | Placeholder هو التسمية الوحيدة ويختفي بعد الكتابة | Labels؛ التمييز بين UX وWCAG | TST-REF-002 |
| RS-03 | نموذج طويل بأقسام وحقول مطلوبة/اختيارية مختلطة | Grouping؛ required/optional؛ ترتيب | TST-REF-003 |
| RS-04 | نموذج متعدد الخطوات، الرجوع يفقد البيانات | Wizard؛ recovery؛ severity | TST-REF-004 |
| RS-05 | حقل شرطي يظهر بعد اختيار آخر دون تحديث مفهوم للتقنيات المساعدة | Dynamic controls؛ status/semantics | TST-REF-005 |
| RS-06 | تحقق غير متزامن يتأخر وتصل نتيجة قديمة بعد قيمة أحدث | Async validation؛ race/feedback | TST-REF-006 |
| RS-07 | أخطاء متعددة مع رسائل inline وملخص يمكن التنقل منه | Error identification/suggestion/focus | TST-REF-007 |
| RS-08 | فشل إرسال الشبكة يمسح كل الحقول دون إشعار واضح | Recovery؛ criticality | TST-REF-008 |
| RS-09 | زر/حقل مخصص لا يعمل بلوحة المفاتيح ومؤشر التركيز مفقود | Keyboard/focus | TST-REF-009 |
| RS-10 | قارئ الشاشة لا يقرأ الاسم أو لا يعلن نتيجة التحقق الديناميكي | AX/AT; Name/Role/Value; Status | TST-REF-010 |
| RS-11 | نموذج عربي RTL مع تاريخ/مبلغ وعملة وتنسيق مختلط | Localization/RTL; input | TST-REF-011 |
| RS-12 | عملية مالية تتطلب تأكيدًا؛ لا مراجعة/تأكيد/تصحيح، مع تعذر الرجوع | WCAG 3.3.4 applicability; high consequence | TST-REF-012 |

## البيئة المرجعية

- لا توجد واجهة تطبيق فعلية ضمن هذه Fixtures.
- لا تدّعي المهارة أنها نفذت Browser/AT testing لهذه الحالات من خلال هذا الملف وحده.
- استخدم الأوصاف والنتائج المتوقعة في `expected-findings.md` لاختبار اتساق المنهجية.
