# المرحلة 2 (`P2`): بناء مجلدات الأدوار الـ 16 وترحيل وتجزئة المهارات

- **Plan ID:** `PLAN-SCE-ROLE-REBUILD` · **Phase:** `P2` · **Wave:** `WAVE-003`, `WAVE-004`
- **الهدف:** إنشاء مجلدات `roles/<role-slug>/` لجميع الأدوار الـ 16 وتزويد كل دور بالحد الأدنى الكافي من المهارات الفرعية (`3–5` مهارات) والأساليب (`SOPs`) والعقود والسياسات.
- **المتطلبات المغطاة:** `REQ-005`..`REQ-011`, `REQ-017`.
- **شروط الدخول:** اكتمال قوالب المرحلة `P1` ومخطط `role-manifest.schema.json`.
- **شروط الخروج:** وجود 16 مجلد دور مكتمل البنية، وتحقق مصفوفة الحد الأدنى للمهارات لكل دور، وتمرير مراجعة `ROLE_INTERACTION_MATRIX.md`.

---

## بطاقات المهام

### `P2-01` — بناء دور `delivery-orchestrator` (Control Plane)

- **الهدف/النتيجة:** إنشاء `roles/delivery-orchestrator/` بـ 5 مهارات فرعية:
  1. `intake-and-scope-framing`
  2. `dag-planning-and-workpackages`
  3. `handoff-and-dependency-control`
  4. `wip-and-baseline-governance`
  5. `audit-routing-and-reporting`
- **المتطلبات:** `REQ-005` · **المالك:** `delivery-orchestrator` · **التوازي:** `PARALLEL_CANDIDATE` (`WAVE-003`)
- **معيار القبول (`AC-005`):** يمتلك الدور المهارات الخمس في `_index.yaml` مع `can_issue_verdict: false` في `ROLE.yaml`.

### `P2-02` — استحداث دور `product-manager` (Product Plane — دور جديد)

- **الهدف/النتيجة:** إنشاء `roles/product-manager/` بـ 4 مهارات فرعية:
  1. `product-vision-and-prd`
  2. `feature-slicing-and-batching`
  3. `feedback-and-backlog-evolution`
  4. `business-acceptance-and-release-signoff`
- **المتطلبات:** `REQ-006` · **الاعتماديات:** `P1-03`, `P1-04` · **المالك:** `product-manager` · **التوازي:** `PARALLEL_CANDIDATE` (`WAVE-003`)
- **معيار القبول (`AC-006`):** ينتج `ProductBrief@1.0.0` في `contracts/produces.yaml` ويمتلك المهارات الأربع.

### `P2-03` — تجزئة وبناء أدوار المنتج والاكتشاف (`requirements-analyst`, `ux-ui-designer`)

- **الهدف/النتيجة:**
  - `roles/requirements-analyst/` (4 مهارات): `elicitation-and-stakeholder-mapping`, `requirement-specification-and-nfrs`, `baseline-and-traceability-governance`, `requirement-change-impact-analysis`.
  - `roles/ux-ui-designer/` (4 مهارات): `user-journeys-and-ia`, `interaction-and-state-matrices`, `design-system-and-accessibility`, `design-handoff-and-fidelity-review`.
- **المتطلبات:** `REQ-007` · **المالك:** `requirements-analyst` · **التوازي:** `PARALLEL_CANDIDATE` (`WAVE-003`)
- **معيار القبول (`AC-007`):** يمتلك كل من الدورين 4 مهارات فرعية مكتملة في `_index.yaml`.

### `P2-04` — بناء أدوار طبقة المعمارية والتصميم الأربعة

- **الهدف/النتيجة:**
  - `roles/domain-architect/` (3 مهارات): `ubiquitous-language-and-glossary`, `bounded-contexts-and-context-map`, `domain-invariants-and-rules`.
  - `roles/solution-architect/` (4 مهارات): `system-views-and-adrs`, `quality-attributes-and-coupling`, `brownfield-discovery-and-debt`, `technology-selection-and-architecture-governance`.
  - `roles/data-architect/` (4 مهارات): `conceptual-logical-physical-modeling`, `transactions-consistency-indexing`, `data-lifecycle-and-migration-design`, `data-classification-and-privacy-design`.
  - `roles/api-contract-architect/` (4 مهارات): `sync-api-contracts`, `async-event-contracts`, `error-models-and-compatibility`, `api-security-and-rate-limit-contracts`.
- **المتطلبات:** `REQ-008` · **المالك:** `solution-architect` · **التوازي:** `PARALLEL_CANDIDATE` (`WAVE-003`)
- **معيار القبول (`AC-008`):** يمتلك كل دور معماري 3–4 مهارات فرعية دون تداخل مع أدوار البناء.

### `P2-05` — بناء أدوار طبقة البناء والتكامل وتفعيل دور الترحيل

- **الهدف/النتيجة:**
  - `roles/backend-engineer/` (5 مهارات): `service-and-handler-implementation`, `persistence-and-migration-coding`, `workers-and-async-processing`, `backend-security-and-error-handling`, `backend-unit-and-integration-tests`.
  - `roles/frontend-engineer/` (5 مهارات): `app-shell-and-routing`, `ui-components-and-design-tokens`, `state-and-api-client-integration`, `responsive-and-a11y-implementation`, `frontend-ui-tests`.
  - `roles/system-integrator/` (4 مهارات): `adapters-and-protocol-bridges`, `e2e-flow-composition`, `integration-resilience-and-retries`, `integration-verification`.
  - `roles/migration-evolution-engineer/` (4 مهارات): `legacy-to-target-mapping`, `cutover-and-rollback-runbooks`, `data-backfill-and-reconciliation`, `brownfield-refactoring-and-strangler-patterns`.
- **المتطلبات:** `REQ-009` · **المالك:** `backend-engineer` · **التوازي:** `PARALLEL_CANDIDATE` (`WAVE-003`)
- **معيار القبول (`AC-009`):** يمتلك كل دور `4–5` مهارات فرعية (`5, 5, 4, 4` على الترتيب) مع عزل `write_scope` واضح في `ROLE.yaml`.

### `P2-06` — بناء أدوار طبقة المنصة والجودة والأمن والاعتمادية

- **الهدف/النتيجة:**
  - `roles/quality-engineer/` (4 مهارات): `test-strategy-and-planning`, `automated-test-suites-and-fixtures`, `performance-regression-and-contract-testing`, `ci-quality-gates-integration`.
  - `roles/security-engineer/` (4 مهارات): `threat-modeling-and-security-design`, `security-controls-and-secure-coding`, `supply-chain-and-vulnerability-ops`, `security-verification-and-qg6-evidence`.
  - `roles/platform-engineer/` (4 مهارات): `ci-cd-and-golden-paths`, `containers-and-iac`, `environment-and-secret-hygiene`, `artifact-provenance-and-release`.
  - `roles/sre-observability-engineer/` (3 مهارات): `telemetry-and-otel-instrumentation`, `slis-slos-and-error-budgets`, `alerting-runbooks-and-recovery`.
- **المتطلبات:** `REQ-010` · **المالك:** `platform-engineer` · **التوازي:** `PARALLEL_CANDIDATE` (`WAVE-003`)
- **معيار القبول (`AC-010`):** يمتلك كل دور تمكيني 3–4 مهارات متوافقة مع NIST SSDF وGoogle SRE وDORA مع `can_issue_verdict: false`.

### `P2-07` — استكمال الأساليب (`SOPs`) وعقود التكامل والسياسات عبر الأدوار الـ 16

- **الهدف/النتيجة:** توحيد ومراجعة `methods/` (`sop-greenfield.md`, `sop-brownfield.md`, `sop-feature-evolution.md`, `sop-blocker-escalation.md`) وعقود `consumes.yaml`/`produces.yaml` وإصدار [`architecture/ROLE_INTERACTION_MATRIX.md`](../../../../software-construction-ecosystem/architecture/ROLE_INTERACTION_MATRIX.md).
- **المتطلبات:** `REQ-011`, `REQ-017` · **الاعتماديات:** `P2-01`..`P2-06` · **المالك:** `delivery-orchestrator` · **التوازي:** `SEQUENTIAL_REQUIRED` (`WAVE-004`)
- **معايير القبول:**
  - `AC-011`: كل عقد منتج في `produces.yaml` له مستهلك مطابق، وكل دور يضم ملفات `SOPs` الأربعة.
  - `AC-017`: جميع ملفات `ROLE.yaml` الـ 16 تضبط `can_issue_verdict: false` وتصرح بحدود عدم التداخل مع `QG-1..QG-7`.
