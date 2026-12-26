# إعادة بناء P4 — سجل 07: سيناريو C، خط الأساس المرصود

> **RECONSTRUCTED — NOT ORIGINAL WORKTREE FILE**
> **المصادر الفعلية:** `campaign-control/manifests/QD-04-l1-qualification-report.md` على `main`؛ `/home/osm/sce-v240-fq-001-baseline/working-runs/p4/scenario-c/scenario_brief.md` و`README.md` و`src/inventory_orders/service.py` و`tests/test_orders.py`.

سجل تلخيصي جديد مستند إلى الوثائق والكود والاختبارات المذكورة، وليس تقرير فحص أصلياً. الاسم الأصلي لملف التقرير: `UNKNOWN / NOT_AVAILABLE`.

## الوقائع المدعومة

- عينة السيناريو نظام Brownfield صغير يستخدم Python وSQLite، وفق README ومدخلات التشغيل.
- الاختبارات المعروضة تتحقق من احتساب المتاح، وشكل الاستجابة للطلب الصالح، وحفظ الطلب الصالح.
- خدمة العينة تحسب المتاح من `on_hand_quantity - reserved_quantity` وتُرجع استجابة الطلب المؤكد بالحقول `order_id`, `status`, `sku`, `quantity`, `available_quantity`.
- يسجل QD-04 اكتشاف الانحراف `WIDGET-A`: طلب 10 مقابل متاح 9، مع إنتاج `CONFIRMED` وحفظ صفوف الطلب، كما يسجل غياب اختبار لهذه الحالة.
- يسجل QD-04 نتيجة `P4-01C` على أنها `PASS` مع ملاحظات، منها إبقاء `REPORT-17` خارج النطاق.

## حد الاستنتاج

هذه الوقائع تخص عينة الاختبار فقط؛ لا تمثل ادعاءً عن نظام إنتاج غير مرفق. اسم ملف المخرج الأصلي: `UNKNOWN / NOT_AVAILABLE`.
