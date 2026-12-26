# P2 — هندسة معمارية النظام والمكونات والتقنيات

**الهدف:** تعريف نموذج قرارات النظام الكلي والمكونات والتوافق والتقنية وإعادة الاشتقاق.

**المتطلبات:** REQ-001, REQ-002, REQ-006, REQ-003, REQ-005, REQ-004, REQ-011, REQ-022

## شروط الدخول
- اكتمال P1-04 واعتماد سجل الفجوات والمتطلبات الذرية الـ24

## المهام
### P2-01 — تعريف نموذج قرار معمارية النظام الكامل
- المشكلة: المواصفة الحالية تذكر System Architecture لكن خريطة المكونات تحتاج دليلاً واضحاً على قرار النظام ككل.
- الهدف: تعريف مخرج معماري على مستوى النظام يسبق ويضبط قرارات المكونات دون فرض أسلوب معماري ثابت.
- المالك: `solution-architect`؛ الحجم: `L` (1.5–3 days (relative pre-baseline range; excludes external wait))؛ المخاطر: RISK-004
- المسارات المملوكة: `docs/plans/sce-v240-functional-completion/design/system-architecture-decision-model.md`
- المدخلات: مخرجات P1-04
- المتطلبات المسبقة: اكتمال واعتماد مخرجات P1-04
- المستبعدات: تعديل عقود JSON Schema العامة قبل مرحلة P3 أو فرض تقنية مسبقة
- شرط الإتمام: تسليم System Architecture Decision Record model, System context and component topology model ومراجعتها واستيفاء جميع معايير القبول المرتبطة بهذه المهمة.
- المخرجات:
  - System Architecture Decision Record model
  - System context and component topology model
- معايير القبول:
  - `AC-023` (REQ-001): نموذج قرار معمارية النظام الكامل يشتق البنية من أدلة المشروع وتصنيفه، ويسمح بالتوصية بمكون واحد أو عدة مكونات دون تحيز. طريقة التحقق: مراجعة نموذج System Architecture Decision Record على حالتي نظام بمكون واحد ونظام متعدد المكونات. الدليل: وثيقة system-architecture-decision-model.md تتضمن معايير الاشتقاق والبدائل.
  - `AC-024` (REQ-002): يحدد نموذج قرار النظام الكامل الحدود التنظيمية للنظام، المكونات، العلاقات، توزيع المسؤوليات، ونقاط التكامل. طريقة التحقق: فحص الحقول الإلزامية في نموذج System Architecture Decision Record. الدليل: مخطط ونموذج System Context and Component Topology مكتمل الحقول.
  - `AC-025` (REQ-006): يتضمن نموذج قرار النظام الكامل حالة صريحة للمجهولات والتعارضات ومستوى الثقة وشروط الإيقاف عند نقص الدليل. طريقة التحقق: اختبار النموذج بحالة نقص دليل والتحقق من منعه للافتراض الصامت. الدليل: قسم stop conditions وحقول confidence/unknowns في system-architecture-decision-model.md.
- الاعتماديات: P1-04
### P2-02 — توحيد قرار المعمارية على مستوى كل مكون
- المشكلة: قد تكون بنية النظام ككل مناسبة بينما تختلف احتياجات المكونات الداخلية؛ لا يكفي اختيار معماري واحد للجميع.
- الهدف: تحديد حقول ومستويات قرار معمارية كل مكون وربطها بقرار النظام.
- المالك: `solution-architect`؛ الحجم: `L` (1.5–3 days (relative pre-baseline range; excludes external wait))؛ المخاطر: RISK-004
- المسارات المملوكة: `docs/plans/sce-v240-functional-completion/design/component-architecture-decision-model.md`
- المدخلات: مخرجات P2-01
- المتطلبات المسبقة: اكتمال واعتماد مخرجات P2-01
- المستبعدات: تعديل عقود JSON Schema العامة قبل مرحلة P3 أو فرض تقنية مسبقة
- شرط الإتمام: تسليم Component Architecture Decision model, Architecture level/scope taxonomy ومراجعتها واستيفاء جميع معايير القبول المرتبطة بهذه المهمة.
- المخرجات:
  - Component Architecture Decision model
  - Architecture level/scope taxonomy
- معايير القبول:
  - `AC-026` (REQ-002): يرتبط نموذج قرار معمارية كل مكون صراحةً بمعرف قرار معمارية النظام الكامل والقيود الموروثة منه. طريقة التحقق: فحص وجود حقل system_architecture_ref وربطه المرجعي. الدليل: وثيقة component-architecture-decision-model.md.
  - `AC-027` (REQ-003): يدعم نموذج المكون اختيار معماريات مختلفة لمكونات مختلفة مع توثيق المستوى (System/Component/Data/Integration/Deployment) والبدائل والمفاضلات. طريقة التحقق: اختبار النموذج بتمثيل مكونين بمعمارتين مختلفتين مع مبرراتهما. الدليل: تصنيف المستويات ونموذج القرار المكوني في component-architecture-decision-model.md.
  - `AC-028` (REQ-006): يفرض نموذج قرار المكون إبقاء القيود غير المحسومة صريحة ومنع اعتماد القرار عند تعارضها مع قيود النظام. طريقة التحقق: مراجعة قواعد التحقق في component-architecture-decision-model.md. الدليل: قواعد التحقق وحالات الرفض الموثقة في النموذج.
- الاعتماديات: P2-01
### P2-03 — بناء نموذج توافق معماري وتقني عابر للمكونات
- المشكلة: الاختيارات المستقلة قد تتعارض في البروتوكولات أو الإصدارات أو نماذج الهوية والبيانات والتشغيل.
- الهدف: تعريف تحليل graph/matrix للتبعيات وواجهات المكونات والقيود العابرة للمكونات.
- المالك: `system-integrator`؛ الحجم: `L` (1.5–3 days (relative pre-baseline range; excludes external wait))؛ المخاطر: RISK-003, RISK-004
- المسارات المملوكة: `docs/plans/sce-v240-functional-completion/design/cross-component-compatibility-model.md`
- المدخلات: مخرجات P2-02
- المتطلبات المسبقة: اكتمال واعتماد مخرجات P2-02
- المستبعدات: تعديل عقود JSON Schema العامة قبل مرحلة P3 أو فرض تقنية مسبقة
- شرط الإتمام: تسليم Cross-component compatibility model, Integration constraints matrix, Conflict resolution rules ومراجعتها واستيفاء جميع معايير القبول المرتبطة بهذه المهمة.
- المخرجات:
  - Cross-component compatibility model
  - Integration constraints matrix
  - Conflict resolution rules
- معايير القبول:
  - `AC-029` (REQ-005): نموذج التوافق العابر للمكونات يمثل مصفوفة/رسم علاقات الواجهات والبروتوكولات والبيانات والهوية ويصنف كل علاقة إلى PASS/FAIL/UNKNOWN. طريقة التحقق: مراجعة نموذج Cross-Component Compatibility Matrix على سيناريو متعدد المكونات. الدليل: وثيقة cross-component-compatibility-model.md ومصفوفة قيود التكامل.
  - `AC-030` (REQ-006): يمنع نموذج التوافق تحويل أي علاقة UNKNOWN أو متعارضة إلى PASS ويُخرج قائمة تعارضات وقواعد حل صريحة. طريقة التحقق: اختبار قواعد الحسم على حالة تعارض بروتوكول وحالة بيانات ناقصة. الدليل: قواعد Conflict Resolution Rules في cross-component-compatibility-model.md.
- الاعتماديات: P2-02
### P2-04 — توحيد تقييم التقنية لكل مكون وربط التوافق بالنظام
- المشكلة: تقييم التقنية يتطلب معلومات تختلف عن وصف architecture options النصي، ومنها lifecycle وlicense وruntime/version والتشغيل.
- الهدف: تعريف سجل تقييم تقنية قابل للمقارنة لكل مكون ثم التحقق من توافق مجموعة الخيارات المختارة معاً.
- المالك: `solution-architect`؛ الحجم: `L` (1.5–3 days (relative pre-baseline range; excludes external wait))؛ المخاطر: RISK-003, RISK-004
- المسارات المملوكة: `docs/plans/sce-v240-functional-completion/design/technology-decision-model.md`
- المدخلات: مخرجات P2-03
- المتطلبات المسبقة: اكتمال واعتماد مخرجات P2-03
- المستبعدات: تعديل عقود JSON Schema العامة قبل مرحلة P3 أو فرض تقنية مسبقة
- شرط الإتمام: تسليم Technology decision record model, Per-component technology scorecard, System stack compatibility assessment ومراجعتها واستيفاء جميع معايير القبول المرتبطة بهذه المهمة.
- المخرجات:
  - Technology decision record model
  - Per-component technology scorecard
  - System stack compatibility assessment
- معايير القبول:
  - `AC-031` (REQ-004): نموذج تقييم التقنية لكل مكون يوثق المتطلبات والقيود ودورة الدعم (lifecycle) والترخيص والتكلفة والأمن والتشغيل، ويميز المرصود عن الموصى به. طريقة التحقق: مراجعة حقول Technology Decision Record وscorecard مقارنةً بمعايير SCE-ARCH-PI-001. الدليل: وثيقة technology-decision-model.md ونموذج scorecard.
  - `AC-032` (REQ-005): يتضمن نموذج التقنية خطوة فحص توافق حزمة التقنيات المختارة عبر المكونات (System Stack Compatibility) وليس تقييم كل مكون بمعزل. طريقة التحقق: فحص ربط scorecard المكوني بمصفوفة التوافق النظامية. الدليل: قسم System Stack Compatibility Assessment في technology-decision-model.md.
  - `AC-033` (REQ-006): يمنع نموذج التقنية اختيار تقنية عند غياب دليل الدعم أو التوافق الأساسي ويسجل الفجوة صراحةً. طريقة التحقق: اختبار النموذج بحالة تقنية غير مدعومة أو مجهولة الترخيص. الدليل: قواعد الإيقاف وحقول المخاطر/المجهولات في technology-decision-model.md.
- الاعتماديات: P2-03
### P2-05 — تحديد دورة حياة القرار وإعادة الاشتقاق والتغيير
- المشكلة: تغيير متطلب أو منصة أو حمل قد يبطل قرارات تابعة دون أن تكون آلية التأثير واضحة.
- الهدف: إرساء قواعد traceability, impact analysis, decision re-evaluation وقرار إعادة الفتح.
- المالك: `solution-architect`؛ الحجم: `M` (0.5–1.5 days (relative pre-baseline range; excludes external wait))؛ المخاطر: RISK-003, RISK-004
- المسارات المملوكة: `docs/plans/sce-v240-functional-completion/design/decision-lifecycle-resynthesis.md`
- المدخلات: مخرجات P2-04
- المتطلبات المسبقة: اكتمال واعتماد مخرجات P2-04
- المستبعدات: تعديل عقود JSON Schema العامة قبل مرحلة P3 أو فرض تقنية مسبقة
- شرط الإتمام: تسليم Decision lifecycle rules, Change impact and resynthesis procedure ومراجعتها واستيفاء جميع معايير القبول المرتبطة بهذه المهمة.
- المخرجات:
  - Decision lifecycle rules
  - Change impact and resynthesis procedure
- معايير القبول:
  - `AC-034` (REQ-006): توثق إجراءات دورة حياة القرار شروط إعادة فتح القرار عند تغير القيود أو ظهور تعارض أو نقص دليل جديد. طريقة التحقق: مراجعة حالات الانتقال في دورة حياة القرار. الدليل: وثيقة decision-lifecycle-resynthesis.md.
  - `AC-035` (REQ-011): تحدد آلية إعادة الاشتقاق كيفية تتبع تغير مدخل واحد لتحديث القرارات التابعة فقط دون إعادة بناء غير مبررة للحل. طريقة التحقق: تتبع سيناريو تغيير حمل/قيد على مكون واحد والتحقق من حصر الأثر. الدليل: إجراء Change Impact and Resynthesis في decision-lifecycle-resynthesis.md.
  - `AC-036` (REQ-022): تحدد إجراءات دورة الحياة متطلب فحص أثر العقود العامة وقواعد SemVer قبل اعتماد أي تغيير قرار يمس عقداً منشوراً. طريقة التحقق: مراجعة ربط دورة حياة القرار بسياسة العقود في CONTRACTS_OVERVIEW.md. الدليل: قسم توافق العقود في decision-lifecycle-resynthesis.md.
- الاعتماديات: P2-04

## شروط الخروج
- جميع مهام المرحلة (P2-01, P2-02, P2-03, P2-04, P2-05) مكتملة وفق معايير القبول وأدلتها المباشرة أو مسجلة كـBLOCKED/NOT_ASSESSED بقرار صريح.
