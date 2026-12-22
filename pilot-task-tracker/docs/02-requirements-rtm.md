# Requirements & Traceability (`RTM`) — TaskFlow Pilot
**Owner Role:** `requirements-analyst` · **Consumes:** `PB-TASKFLOW-001`

| Req ID | النوع | الصياغة الذرية | المعيار القياسي (`NFR / Acceptance`) |
|---|---|---|---|
| `TF-REQ-001` | `FUNCTIONAL` | يجب أن يدعم النظام إنشاء مهمة (`title`, `status`) واسترجاع قائمة المهام وتحديث الحالة وحذفها. | `POST/GET/PATCH/DELETE /api/v1/tasks` ترجع `201/200/200/204`. |
| `TF-REQ-002` | `SECURITY` | يجب رفض أي طلب API بدون `Authorization: Bearer <token>` صالح. | إرجاع `401 Unauthorized` عند غياب أو خطأ التوكن، وعدم كشف أسرار في السجلات. |
| `TF-REQ-003` | `DATA` | يجب حفظ المهام في SQLite عبر سجل ترحيل معتمد (`001_init.sql`) مع قيود `CHECK` على الحالة. | رفض أي `status` خارج `todo|in_progress|done` برمز `400`. |
| `TF-REQ-004` | `OPERABILITY` | يجب توفير `/healthz` و`/metrics` وسجلات JSON منظمة. | استجابة `/healthz` خلال `< 50ms` بحالة `200 OK`. |
| `TF-REQ-005` | `QUALITY` | يجب تغطية الواجهة والـ API والبيانات باختبارات آلية قابلة للتشغيل المحلي. | اجتياز جميع اختبارات الوحدة والتكامل والأمن بنسبة `100%`. |
