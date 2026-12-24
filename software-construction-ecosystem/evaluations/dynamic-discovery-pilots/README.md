# تجارب اكتشاف المشروع واختيار الأدوار الديناميكي

هذا الملف يثبت النتائج المكتوبة للسيناريوهات الثمانية المطلوبة. التجارب مواصفات ولا تنشئ أنظمة إنتاجية.

| السيناريو | خصائص الحسم | التشكيلة المتوقعة المبررة | المعمارية/التقنية المبدئية | نقطة التوقف |
|---|---|---|---|---|
| 1. تطبيق أعمال داخلي بسيط | نطاق صغير، مستخدمون معروفون، لا حساسية مرتفعة | delivery-orchestrator, product-manager, requirements-analyst, solution-architect, backend-engineer أو frontend-engineer, quality-engineer | يبقى القرار المعماري والتقني مؤجلاً لاكتشاف القيود | لا يوجد |
| 2. نظام مالي حساس | معاملات وحماية بيانات وتنظيم ومعايير حساسة | requirements-analyst, solution-architect, domain-architect, data-architect, security-engineer, backend-engineer, quality-engineer, sre-observability-engineer | بوابة إلزامية؛ لا اختيار تقنية قبل الضوابط | قرار التنظيم/الأمن يتطلب موافقة بشرية |
| 3. منصة متعددة الواجهات والتكاملات | واجهات وبيانات وأجزاء تكاملية متعددة | solution-architect, domain/data/api, frontend/backend, system-integrator, platform, quality | قرار بالواجهات والتكاملات بعد مقارنة عقدية | لا يوجد |
| 4. Mobile/Offline-first | Offline sync وتعارضات وحالات مستقرة | ux-ui-designer, solution-architect, frontend-engineer, data-architect, security-engineer, platform, quality | نمط مزامنة وغير حسم تقني مبكر | مخاطر التعارض لا تحسم آلياً |
| 5. بيانات/حدث كثيف | throughput، latency، consistency، migration | data-architect, solution-architect, backend-engineer, platform-engineer, sre, quality | يقارن البث والقواعد والـevent broker عبر البوابات الأربع | benchmark/Poc مطلوب عند عدم اليقين |
| 6. Brownfield مع ترحيل | baseline قديم، ديون، dependency legacy | solution-architect, migration-evolution-engineer, data/api/domain, backend, platform, quality | Strangler/ترحيل تدريجي وقياس baseline | استمرار التقنية القديمة يحتاج دليل كلفة |
| 7. خدمة صغيرة محدودة النطاق | نطاق صغير، دورات قليلة، تفويض واضح | delivery-orchestrator, requirements-analyst, solution-architect بحدود، backend-engineer, quality | معماري أخف ومسار Lightweight | لا إضافة أدوار اختيارية بلا مبرر |
| 8. قرار تنظيمي أو أمني غير حاسم | حقول تنظيمية أو مخاطر إنتاجية غير محسومة | requirements-analyst, solution-architect, security-engineer, product-manager أو المالك المطلوب | لا اختيار تنفيذ نهائي قبل القرار | توقف إلزامي عند نقص القرار البشري |

## قاعدة قبول التجارب

تثبت التجارب اختلاف التشكيلة والأدوار والمعمارية حسب الخصائص، وتظهر عدم الحسم عند المجهول. اختبار السيناريو 8 يجب أن ينتهي بحالة `blocked` أو `decision_required` ولا ينتقل إلى التنفيذ.
