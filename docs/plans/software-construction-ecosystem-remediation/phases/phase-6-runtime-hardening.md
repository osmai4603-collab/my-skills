# المرحلة 6 (`P6`): تأهيل `Runtime` المنسّق والـ`Adapters` والأمن والتشغيل

- **الهدف:** بناء `Adapter Contract` موحد في `orchestrator-runtime`، وتأمين `Identity/RBAC/Approval/OTel/DR`، وتشغيل `Pilot` محدود مضبوط لـ2–3 مهارات معتمدة فقط.
- **المتطلبات المغطاة:** `REQ-027`, `REQ-028`, `REQ-029`
- **الاعتماديات:** تعتمد على إثبات التكامل وحدود `QG` في `P5`.

---

## المهام

### `P6-01` — تنفيذ `Adapter Contract` موحد و`Idempotency` في `orchestrator-runtime`

- **المتطلبات:** `REQ-027`
- **الاعتماديات:** `P5-03` (`CONTRACT`)
- **المخرجات المتوقعة:**
  - `software-construction-ecosystem/orchestrator-runtime/internal/adapter/`
  - `software-construction-ecosystem/orchestrator-runtime/contracts/adapter-contract.json`
- **خطوات التنفيذ:**
  1. تنفيذ `Adapter Contract` بـ`version pinning`, `capability declaration`, `timeouts`, `health checks`.
  2. تنفيذ `persistent idempotency` و`deduplication` داخل المحولات لتحمل إعادة المحاولة `at-least-once`.
  3. تشغيل `go test -race ./...` وإثبات اكتماله دون سباقات تزامن.
- **معايير القبول:** `AC-027`.
- **المالك:** `Runtime Owner` | **الموجة:** `WAVE-014` (`SEQUENTIAL_REQUIRED`)

### `P6-02` — تأمين `Runtime` (`Identity/RBAC/Approval/OTel/DR/Crash Recovery`)

- **المتطلبات:** `REQ-028`
- **الاعتماديات:** `P6-01` (`SECURITY`)
- **المخرجات المتوقعة:**
  - `software-construction-ecosystem/orchestrator-runtime/internal/auth/`
  - `software-construction-ecosystem/orchestrator-runtime/docs/DR_AND_RETENTION.md`
  - `software-construction-ecosystem/orchestrator-runtime/docs/SECURITY_REVIEW_REPORT.md`
- **خطوات التنفيذ:**
  1. إضافة `Identity + RBAC + Approval binding` للأوامر ذات الأثر وعزل بيانات المشاريع والمستأجرين.
  2. إضافة `Metrics/Tracing/Logs/Alerting` (`OpenTelemetry`) مع حجب البيانات الحساسة، وخطة `Backup/Restore/DR/Retention`.
  3. تنفيذ اختبارات `crash/restart`, `partial state`, `cancellation`, `concurrency`، واستصدار مراجعة أمنية مستقلة.
- **معايير القبول:** `AC-028`.
- **المالك:** `Runtime Owner & Security Reviewer` | **الموجة:** `WAVE-015` (`SEQUENTIAL_REQUIRED`)

### `P6-03` — تشغيل `Pilot` محدود لـ2–3 مهارات معتمدة عبر `Runtime Adapters`

- **المتطلبات:** `REQ-029`
- **الاعتماديات:** `P6-02` (`INTEGRATION`)
- **المخرجات المتوقعة:** `software-construction-ecosystem/orchestration/PILOT_RUNTIME_EVIDENCE.md`
- **خطوات التنفيذ:**
  1. تفعيل 2–3 مهارات معتمدة فقط في `Registry` بيئة غير إنتاجية، مع إبقاء بقية المهارات معطلة حتى اعتمادها.
  2. تنفيذ سير عمل كامل وقياس الاستعادة والتزامن وجمع سجلات `OTel` و`Audit Log`.
- **معايير القبول:** `AC-029`.
- **المالك:** `Runtime Owner` | **الموجة:** `WAVE-016` (`SEQUENTIAL_REQUIRED`)
