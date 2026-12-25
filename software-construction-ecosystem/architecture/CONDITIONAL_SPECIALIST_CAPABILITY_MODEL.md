# نموذج التخصصات والقدرات المشروطة

**Document ID:** `SCE-ARCH-CAP-001` · **Version:** `1.0.0`

## القاعدة

الأدوار الـ16 والمهارات الحالية ليست قائمة إلزامية لكل مشروع. تستخدم المنظومة فهرس المهارات الحالي، ثم تكشف فجوات القدرة بدلاً من إسناد عمل غير مناسب إلى أقرب دور متاح.

## مصفوفة توجيه استرشادية

| إشارة المشروع | قدرات يجب فحصها | التخصص الذي يُستدعى عند انطباق الحاجة |
|---|---|---|
| قواعد أعمال ومعاملات مالية/محاسبية | سلامة القيود، الدقة، الترحيل، التسوية والتدقيق | خبير مجال مالي/محاسبي مع Domain وBackend وQA |
| مستودع بيانات/تحليلات/تقارير | ingestion، transformation، dimensional modeling، lineage | Data Architect مع اختصاصي Data Engineering إذا لم تغطِ المهارات الحالية التنفيذ المطلوب |
| تدفق أحداث أو معالجة آنية | event semantics، ordering، replay، idempotency | API Contract + System Integrator + Backend؛ وخبير Streaming عند وجود فجوة |
| تطبيق Mobile/Offline-first | platform APIs، local persistence، synchronization، lifecycle | UX/UI + Frontend/Platform حسب التقنية المختارة؛ وخبير Mobile عند عدم كفاية التغطية |
| Embedded/IoT | قيود الأجهزة، بروتوكولات، تحديثات، سلامة وموثوقية | خبير Embedded/IoT؛ لا يفترض أن Backend/Frontend العام يغطيها |
| AI/ML | البيانات والنماذج والتقييم والانحياز والتشغيل والمراقبة | خبير AI/ML وData؛ مع الأمن والجودة عند انطباقها |
| ERP/أنظمة مؤسسية | تعدد المجالات، workflows، صلاحيات، تكامل وترحيل | Product + Requirements + Domain + Data + API + Backend + Integration، حسب نطاق المشروع |
| منتج Web تقليدي | تجربة المستخدم، API، Backend، Frontend، جودة | المهارات العامة ذات الصلة فقط |
| مكتبة أو CLI أو Developer Tool | واجهة المطور، التوافق، التوزيع والتوثيق | Backend/Platform/QA حسب الحاجة؛ لا يفرض UX/UI كامل أو قاعدة بيانات |
| تكامل أنظمة فقط | mapping، protocol، error/retry، reconciliation، observability | API Contract + System Integrator + QA/SRE عند الحاجة |

هذه المصفوفة إشارات لا قرارات تلقائية، ولا تعني أن كل تخصص مذكور موجود كمهارة معتمدة داخل المنظومة.

## حالات تغطية القدرة

- `covered_by_assessed_skill`: توجد مهارة مناسبة ولديها تقييم يغطي السياق المطلوب.
- `covered_but_not_assessed`: توجد مهارة مرشحة لكن قدرتها غير مثبتة.
- `partially_covered`: تغطي المهارة جزءاً من العمل فقط.
- `missing_skill`: لا توجد مهارة مناسبة.
- `external_expert_required`: تتطلب القدرة خبيراً/جهة خارجية.
- `not_applicable`: ثبت عدم الحاجة مع مبرر.

## قاعدة منع سد الفجوات بالتخمين

لا يغير المنسق اسم مهارة عامة لتغطية تخصص مفقود، ولا يضيف تقنية أو Profile أو مخرجات بلا مالك. كل فجوة مؤثرة تظهر في الخطة والتقرير مع أثرها وخيارات المعالجة وصاحب القرار.
