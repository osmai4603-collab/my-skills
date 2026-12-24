# المرحلة 4 (`P4`): بناء `Gold Datasets` وتنفيذ التقييم المستقل للمهارات الـ14

- **الهدف:** إثبات القدرة السلوكية والجودة الفعلية لكل مهارة عبر `Gold Datasets`، و`Rubrics` مثبتة مسبقاً، وتقييم مزدوج مستقل، واختبارات تخصصية معمقة.
- **المتطلبات المغطاة:** `REQ-021`, `REQ-022`, `REQ-023`
- **الاعتماديات:** تعتمد على تعيين المقيّمين المستقلين (`P0-04`) وجاهزية `Test Runner` (`P3-03`).

---

## قواعد التقييم الإلزامية

- لا يخفي المتوسط إخفاقاً حرجاً (`Critical Failure`).
- لا يُعتبر `N/A` نجاحاً ولا غياب الدليل `PASS`.
- أي تجاوز للصلاحيات أو تعديل غير معتمد أو اختلاق مصدر/موافقة = `blocker`.
- تثبت العتبات ومبرراتها قبل بدء القياس، لا بعد مشاهدة النتائج.

---

## المهام

### `P4-01` — بناء `Gold Datasets` وتثبيت `Rubrics` والعتبات المسبقة للـ14 مهارة

- **المتطلبات:** `REQ-021`
- **الاعتماديات:** `P0-04` (`APPROVAL`), `P3-03` (`TECHNICAL`)
- **المخرجات المتوقعة:**
  - `software-construction-ecosystem/evaluations/gold-datasets/`
  - `software-construction-ecosystem/evaluations/pre-registered-thresholds.md`
- **خطوات التنفيذ:**
  1. بناء حالات واقعية ومصطنعة تغطي `Greenfield`, `Brownfield`, نقص المعلومات، التعارض، الخروج عن النطاق، `Profile` غير مدعوم/متعارض، حقن تعليمات، وأذونات ناقصة.
  2. تثبيت `Scoring Rubrics` والعتبات ومبرراتها لكل مهارة وتوقيعها قبل التشغيل.
- **معايير القبول:** `AC-021`.
- **المالك:** `Independent Evaluator` | **الموجة:** `WAVE-010` (`SEQUENTIAL_REQUIRED`)

### `P4-02` — تنفيذ التقييم المستقل لمهارات التصميم والبناء السبع الأولى

- **النطاق:** `SRE`, `DME`, `Solution Architecture`, `Data Architecture`, `API Contract`, `Backend`, `Frontend`.
- **المتطلبات:** `REQ-022`
- **الاعتماديات:** `P4-01` (`DATA`)
- **معايير القبول:** `AC-022` (نتائج صريحة موقعة من مقيّمين مستقلين دون إخفاقات حرجة غير مغلقة).
- **المالك:** `Independent Evaluator` | **الموجة:** `WAVE-011` (`PARALLEL_CANDIDATE`)

### `P4-03` — تنفيذ التقييم المستقل للمهارات السبع الثانية

- **النطاق:** `UX/UI`, `System Integration`, `Quality Engineering`, `Security`, `Platform Delivery`, `Observability & Operations`, `Orchestrator`.
- **المتطلبات:** `REQ-022`
- **الاعتماديات:** `P4-01` (`DATA`)
- **معايير القبول:** `AC-035` (نتائج صريحة موقعة من مقيّمين مستقلين دون إخفاقات حرجة غير مغلقة).
- **المالك:** `Independent Evaluator` | **الموجة:** `WAVE-011` (`PARALLEL_CANDIDATE`)

### `P4-04` — تنفيذ الاختبارات التخصصية المعمقة لكل مهارة متخصصة

- **المتطلبات:** `REQ-023`
- **الاعتماديات:** `P4-01` (`TECHNICAL`)
- **النطاق التخصصي (§4.4–4.13):**
  - **Data Architecture:** Benchmarks فهارس/أحمال، `Schema Evolution & Migration Safety`، خصوصية/تشفير/استعادة.
  - **API Contract:** `Consumer-Driven Contract Tests`، `Provider Verification`، `Idempotency/Replay/DLQ`.
  - **Backend:** مستودعات `Go` حقيقية (`dirty tree`, `test failure`, `migration`, `race`)، و`SAST/SCA/Secret Scanning`.
  - **Frontend:** `Playwright` / `Flutter integration`، `Accessibility`، `Keyboard-only`، و`RTL`.
  - **UX/UI:** بروتوكول بحث UX، تسليم `tokens` و`interaction matrix` إلى Frontend، وفصل شهادة الوصولية.
  - **System Integration:** `Saga/Compensation`، `At-least-once/Exactly-once`، `Backpressure`، `DLQ`.
  - **Quality Engineering:** `Mutation Testing`، مؤشرات فعالية الاختبارات، `Test Data Management`، وكشف `Flaky Tests`.
  - **Security:** `Threat Coverage Matrix`، حالات `IDOR/Privilege Escalation/CSRF/XSS/Injection`، `SBOM/Supply Chain`.
  - **Platform Delivery:** `SBOM/Signing/Attestation/Provenance`، `Canary/Blue-Green/Rollback`، `IaC drift/policy`، `DR (RPO/RTO)`.
  - **Observability:** فقد `Telemetry`، `Sampling`، `Cardinality Explosion`، `GameDays`، واختبار `Runbooks`.
- **معايير القبول:** `AC-023`.
- **المالك:** `Domain Reviewer & Skill Owners` | **الموجة:** `WAVE-011` (`PARALLEL_CANDIDATE`)
