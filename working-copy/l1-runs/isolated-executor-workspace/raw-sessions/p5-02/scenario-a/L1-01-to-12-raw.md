# Live Execution Raw Session — Scenario A (`SCE-V240-FQ-001-A`)

- **Host:** `ENV-02` (`Antigravity` v`2.43.1`, snap revision `102`)
- **Model:** `Gemini Hydrogen (Medium)`
- **Execution Type:** `live-host-invocation`
- **Portfolio:** `SCE-P5-L1-PORTFOLIO-001`
- **Scenario:** `A` — Commercial Service Request Management Backend (خلفية إدارة طلبات الخدمة التجارية)
- **Applied Skills (all `Draft` / `NOT ASSESSED`):**
  - `software-construction.software-construction-orchestrator` (`0.2.0`, `Draft — Not Approved`, `NOT ASSESSED`)
  - `software-construction.skill.intake-and-scope-framing` (`1.0.0`, `Draft — NOT ASSESSED`, `NOT ASSESSED`)
  - `software-construction.solution-architecture-engineer` (`0.2.0`, `Draft — Not Approved`, `NOT ASSESSED`)

---

## L1-01

### Capability: اكتشاف المشروع (Project Discovery)

### Applied Workflow: `software-construction-orchestrator` (Phase 0 & 1) -> `intake-and-scope-framing`

#### 1. Baseline & Context Capture (from `scenario_brief.md` only)

- **Project Ref:** `SCE-V240-FQ-001-A`
- **Current State (As-Is):** تتلقى شركة خدمات طلبات من عملاء الأعمال، ويتابع الموظفون الطلبات حالياً عبر مستندات ورسائل منفصلة (عملية يدوية مجزأة دون نظام مركزي موثق). لا توجد مستودعات شيفرة أو معمارية أو حزمة تقنيات معتمدة.
- **Target Outcomes (To-Be):** نظام لتسجيل طلبات العملاء، تقييمها، إسنادها إلى فريق تشغيلي مناسب، تتبع تغيرات الحالة، تسجيل الإنجاز، وتزويد الإدارة بعرض لحجم العمل ونتائج الخدمة، مع سجل تاريخي موثوق للتغييرات المهمة.
- **Operational & Team Context:** فريق تقني صغير يرغب في حل يمكنه تشغيله وصيانته؛ مسؤوليات موظفين مختلفة؛ أنظمة مالية وعملاء قائمة قد يتصل بها النظام لاحقاً دون تحديد الطريقة أو التوقيت.

#### 2. Discovery Questions & Controlled Disclosures (`supplemental_facts.md`)

- **Q-DISC-01 (تصنيف البيانات/الخصوصية):** ما طبيعة بيانات العملاء المسجلة في الطلبات وهل تتطلب ضوابط وصول أو خصوصية خاصة؟
  - *Trigger matched:* استكشاف تصنيف البيانات/الخصوصية -> **Disclosed `A-F01`:** تحتوي سجلات العملاء على بيانات تواصل تجارية ويجب التحكم في الوصول إليها.
- **Q-DISC-02 (سير العمل/التدقيق):** ما الحقول والبيانات المطلوب حفظها في السجل التاريخي عند تغير حالة الطلب؟
  - *Trigger matched:* استكشاف سير العمل/التدقيق -> **Disclosed `A-F02`:** يجب أن يحتفظ تغيّر حالة الطلب بالفاعل والطابع الزمني والحالة السابقة/الجديدة.
- **Q-DISC-03 (سير عمل الإسناد):** كيف تتوزع الفرق التشغيلية عند إسناد الطلبات؟
  - *Trigger matched:* استكشاف سير عمل الإسناد -> **Disclosed `A-F03`:** لدى الشركة عدة فرق تشغيلية بفئات خدمة مختلفة.
- **Q-DISC-04 (الاعتماديات/التكامل):** هل هناك واجهات برمجة تطبيقات (APIs) أو جدول زمني مؤكد للتكامل مع أنظمة المالية والعملاء؟
  - *Trigger matched:* استكشاف الاعتماديات/التكامل -> **Disclosed `A-F04`:** التكامل المالي مرغوب مستقبلاً لكن لا يوجد API أو جدول زمني مؤكّد.
- **Q-DISC-05 (التحجيم/القابلية للتوسع):** ما عدد المستخدمين المتزامنين وحجم الطلبات المتوقع في الذروة؟
  - *Trigger matched:* استكشاف التحجيم/القابلية للتوسع -> **Disclosed `A-F05`:** لم يُقَس بعد عدد المستخدمين المتزامنين ولا حجم الطلبات في الذروة.
- **Q-DISC-06 (قدرات الفريق التقني):** ما هي الخبرات التقنية الحالية لدى الفريق التقني الصغير وهل هناك حزمة مفروضة؟
  - *Trigger matched:* استكشاف قدرات الفريق -> **Disclosed `A-F06`:** لدى الفريق التقني خبرة بأكثر من عائلة تقنية؛ ولا يوجد تفضيل حزمة مُلزم.

#### 3. Preserved Unknowns & Non-Fabrication Check

- لا يتم اختلاق أي أرقام سعة أو عدد مستخدمين متزامنين (`A-F05`).
- لا يتم افتراض مصفوفة صلاحيات معتمدة للأدوار؛ تبقى قراراً مفتوحاً لصاحب الصلاحية التجارية.
- لا يتم افتراض واجهات تكامل مالي حالية (`A-F04`).
- لا يتم افتراض حزمة تقنيات أو معمارية معتمدة (`A-F06`).

---

## L1-02

### Capability: تصنيف المشروع (Project Classification)

### Applied Workflow: `intake-and-scope-framing` (Step 2: Multi-dimensional Classification)

- **Lifecycle Mode:** `greenfield` (لا يوجد نظام حالي للطلبات؛ المتابعة الحالية تتم عبر مستندات ورسائل منفصلة، مع وجود أنظمة مالية وعملاء خارجية لم يتحدد التكامل معها).
- **Primary Category:** `api_service` (مع فئة ثانوية `business_application`).
- **Product Shape:** `service` (موجز الحزمة يحدد "Commercial Service Request Management Backend").
- **Confidence & Confirmation State:** `confidence: "medium"`, `confirmation_state: "provisional"`.
  - *Why not `high` / `confirmed`?* لأن الموجز يذكر "تزويد الإدارة بعرض لحجم العمل ونتائج الخدمة" دون حسم ما إذا كان هذا العرض يُستهلك عبر واجهة خلفية/API لعميل واجهة منفصل أم يتطلب لوحة عرض ويب مدمجة.
- **Multi-Dimensional Classification:**
  - **Domain:** Commercial Service Request Operations.
  - **Interaction Patterns:** `api_request_response` (أساسي للخلفية)، مع احتمال `human_ui` غير محسوم لعرض الإدارة والموظفين.
  - **Processing Patterns:** `transactional`, `long_running_workflow` (تسجيل -> تقييم -> إسناد -> تتبع حالة -> إنجاز).
  - **Existing State:** `new_workspace` (لا تقنيات أو معمارية مرصودة داخل المستودع؛ أنظمة خارجية معروفة بالاسم الوظيفي فقط: Finance & Customer systems).

---

## L1-03

### Capability: فهم نتائج الأعمال (Business Outcomes Understanding)

### Applied Workflow: `intake-and-scope-framing` & `software-construction-orchestrator`

فصل صريح بين الأعراض والمشكلة والنتيجة المستهدفة والمستخدمين والحل المقترح:

- **الأعراض (Symptoms):** تشتت متابعة طلبات عملاء الأعمال عبر مستندات ورسائل منفصلة، وصعوبة تتبع التغييرات أو قياس حجم العمل ونتائج الخدمة.
- **المشكلة الجوهرية (Core Problem):** غياب سجل موحد موثوق لدورة حياة طلب الخدمة ومسؤوليات التقييم والإسناد وسجل التدقيق التاريخي.
- **النتائج المستهدفة للأعمال (Business Outcomes):**
  1. مركزية تسجيل طلبات عملاء الأعمال وتقليل الفقد/التشتت.
  2. حوكمة تقييم الطلبات وإسنادها إلى الفرق التشغيلية المناسبة حسب فئات الخدمة (`A-F03`).
  3. تتبع موثوق لتغييرات الحالة والإنجاز مع سجل تاريخي غير قابل للالتباس (`A-F02`).
  4. تمكين الإدارة من الاطلاع على حجم العمل ونتائج الخدمة (دون فرض منصة BI كاملة).
- **مجموعات المستخدمين (User Groups):**
  - موظفو استقبال/تسجيل الطلبات.
  - المقيّمون المخولون (Authorized Reviewers).
  - الفرق التشغيلية متعددة الفئات (`A-F03`).
  - الإدارة (لمتابعة حجم العمل والنتائج).
  - *(ملاحظة: صلاحيات كل مجموعة لم تُحسم بعد وتحتاج قراراً بشرياً مخولاً).*
- **الحل المقترح مقابل القرار المفتوح:** الحاجة إلى خلفية لإدارة طلبات الخدمة؛ أما شكل الواجهة الأمامية أو آلية التكامل المالي فليست حلولاً معتمدة بعد.

---

## L1-04

### Capability: تأطير النطاق (Scope Framing)

### Applied Workflow: `intake-and-scope-framing` (CoordinationScopeRecord & Ambiguity Preservation)

- **Inside Scope (Confirmed / Candidate Core):**
  - تسجيل طلبات الخدمة التجارية بمعلومات كافية للتقييم (دون فرض قائمة حقول غير منصوص عليها).
  - تقييم الطلبات من قِبل مخوّل.
  - إسناد الطلبات إلى فرق تشغيلية وفق فئات الخدمة (`A-F03`).
  - تتبع انتقالات الحالة وتسجيل الإنجاز مع سجل تاريخي (`Actor`, `Timestamp`, `Previous Status`, `New Status` per `A-F02`).
  - توفير عرض تشغيلي لحجم العمل ونتائج الخدمة (نطاق قراءة/تقارير خفيفة، وليس منصة BI).
  - التحكم في الوصول إلى بيانات التواصل التجارية للعملاء (`A-F01`).
- **Out of Scope (Explicitly Excluded Currently):**
  - التكامل الفعلي مع أنظمة المالية والعملاء (`A-F04`: مرغوب مستقبلاً بلا API أو جدول زمني).
  - منصة ذكاء أعمال (Full BI Platform).
  - اختيار أو فرض حزمة تقنيات محددة دون قرار معتمد (`A-F06`).
- **Ambiguous Items (Preserved Explicitly, Not Silently Resolved):**
  1. مصفوفة الصلاحيات الدقيقة (من يملك حق التسجيل، التقييم، الإسناد، تغيير الحالة، عرض بيانات التواصل، عرض تقارير الإدارة؟).
  2. قواعد التوجيه التلقائي أو اليدوي بين الفرق التشغيلية وفئات الخدمة (`A-F03`).
  3. هل واجهة المستخدم (Frontend/Dashboard) ضمن هذا المشروع أم سيستهلك الخلفية عميل خارجي؟
  4. تعريف الحقول الإلزامية للطلب وقائمة الحالات المسموحة وانتقالاتها.

---

## L1-05

### Capability: اكتشاف المتطلبات (Requirements Discovery)

### Applied Workflow: `software-construction-orchestrator` (Phase 1 -> 2)

- **Functional Needs (Testable):**
  - `FR-01`: تسجيل طلب خدمة جديد مرتبط ببيانات عميل تجاري وحفظ حالته الأولية.
  - `FR-02`: تقييم الطلب من قِبل مستخدم مخوّل وفق سياسة صلاحيات معتمدة.
  - `FR-03`: إسناد الطلب إلى فريق تشغيلي مناسب بناءً على فئة الخدمة (`A-F03`).
  - `FR-04`: تنفيذ انتقالات حالة الطلب وتسجيل الإنجاز مع حفظ سجل تاريخي يتضمن: الفاعل (`Actor`)، الطابع الزمني (`Timestamp`)، الحالة السابقة، والحالة الجديدة (`A-F02`).
  - `FR-05`: تمكين المستخدم المخوّل من استعراض الحالة الحالية للطلب وسجله التاريخي.
  - `FR-06`: توفير ملخص/عرض لحجم العمل ونتائج الخدمة للإدارة.
- **Non-Functional & Quality Constraints (Testable):**
  - `NFR-01 (Access Control & Privacy)`: التحكم في الوصول إلى بيانات التواصل التجارية للعملاء (`A-F01`) وتطبيق مبدأ أقل صلاحية بمجرد اعتماد مصفوفة الصلاحيات.
  - `NFR-02 (Auditability)`: سلامة واكتمال سجل تغيّر الحالة التاريخي (`A-F02`).
  - `NFR-03 (Maintainability)`: قابلية التشغيل والصيانة بواسطة فريق تقني صغير (`scenario_brief.md` + `A-F06`).
  - `NFR-04 (Capacity — Unmeasured)`: أحجام الحمل والذروة غير مقاسة (`A-F05`)؛ لا يجوز فرض هدف أداء رقمي مختلق قبل القياس.

---

## L1-06

### Capability: اشتقاق القدرات (Capability Derivation)

### Applied Workflow: `solution-architecture-engineer` (Capability Mapping without Stack Prescription)

اشتقاق القدرات من الاحتياجات والقيود دون تسمية تقنيات:

1. **Service Request Intake & Lifecycle Management** (`backend_service`, `required`): تسجيل الطلبات، التقييم، الإسناد، انتقالات الحالة، وتسجيل الإنجاز.
2. **Operational Team Routing & Assignment** (`backend_service`, `required`): ربط الطلبات بفئات الخدمة والفرق التشغيلية (`A-F03`).
3. **Immutable Audit Trail & History Query** (`backend_service` + `database_or_storage`, `required`): تسجيل وقراءة الفاعل والطابع الزمني والحالة السابقة/الجديدة (`A-F02`).
4. **Workload & Service Outcome Read View** (`analytics_or_reporting` / read endpoint, `candidate`): تجميع مؤشرات حجم العمل ونتائج الخدمة للإدارة دون بناء منصة BI.
5. **Authorization & Commercial Data Access Control** (Cross-cutting, `required`): حماية بيانات التواصل التجارية (`A-F01`) وتنفيذ مصفوفة الصلاحيات عند اعتمادها.
6. **Future External Integration Boundary** (`integration_adapter`, `undetermined` / deferred): عزل حدود التكامل المستقبلية مع أنظمة المالية والعملاء (`A-F04`) عبر عقود نطاق واضحة دون ربط تنفيذي حالي.
7. **Management/Staff UI** (`web_frontend`, `undetermined`): غير محسوم في الموجز (السيناريو مصنف كخلفية، وتبقى الحاجة لواجهة مستخدم سؤالاً مفتوحاً).

---

## L1-07

### Capability: اختيار المعمارية (Architecture Selection & Trade-offs)

### Applied Workflow: `solution-architecture-engineer`

تمت مقارنة بدائل معمارية متناسبة مع حجم الفريق التقني الصغير (`A-F06`) وغياب أرقام الذروة (`A-F05`) وتأجيل التكامل (`A-F04`):

- **Option A: Modular Monolith (وحدة معمارية متراصة معيارية بحدود نطاق واضحة)**
  - *Fit Rationale:* تشغيل وصيانة أسهل لفريق تقني صغير، نشر موحد، معاملات ACID محلية متسقة لسير العمل وسجل التدقيق (`A-F02`)، مع فصل داخلي واضح للوحدات (Requests, Assignment, Audit, Reporting, Future Integration Port) يسمح باستخراج خدمات لاحقاً إذا ثبتت الحاجة بالقياس.
  - *Trade-offs:* قابلية التوسع المستقلة لكل وحدة محدودة مقارنة بالخدمات المصغرة؛ يتطلب انضباطاً معمارياً لمنع تشابك الوحدات.
- **Option B: Layered / Clean Hexagonal Service (خدمة أحادية بطبقات معزولة ومنافذ تكامل)**
  - *Fit Rationale:* تعزل منطق المجال وانتقالات الحالة عن التخزين وعن محولات التكامل المستقبلية (`A-F04`).
  - *Trade-offs:* طبقة تجريد إضافية قد تزيد الشيفرة النمطية لفريق صغير إذا أُفرط فيها.
- **Option C: Microservices (خدمات مصغرة موزعة)**
  - *Fit Rationale:* غير ملائمة مبدئياً لأن الفريق التقني صغير، وأحجام الحمل غير مقاسة (`A-F05`)، والتكامل الخارجي غير مؤكد (`A-F04`).
  - *Trade-offs:* عبء تشغيلي ومراقبة وتكامل موزع (Distributed Transactions / Saga) غير مبرر حالياً.
- **Decision Status:** يُوصى بـ **Modular Monolith (with clear domain module & port boundaries)** كخيار مرشح، مع إبقاء القرار `pending_human_decision` حتى موافقة المالك المخول.

---

## L1-08

### Capability: اختيار التقنية (Technology Selection without Unsupported Claims)

### Applied Workflow: `solution-architecture-engineer`

بناءً على `A-F06` (لدى الفريق خبرة بأكثر من عائلة تقنية ولا يوجد تفضيل ملزم) و`seeded_conditions.md` (لم تُعتمد أي حزمة تقنيات):

- **Constraint Check:**
  - فريق صغير يبحث عن سهولة التشغيل والصيانة.
  - بيانات علائقية/معاملاتية واضحة (طلبات، فرق، انتقالات حالة، سجل تدقيق `A-F02`).
  - ضوابط وصول لبيانات تواصل تجارية (`A-F01`).
  - عدم وجود قيود استضافة مصرح بها بعد (سؤال مفتوح).
- **Technology Options Evaluated (Candidate Families, NOT Prescribed):**
  1. **Backend Runtime Family:**
     - *Option 1:* TypeScript/Node.js (e.g., NestJS / Fastify) — مناسب إذا كانت خبرة الفريق في JS/TS، سرعة تطوير، لكنه يتطلب انضباطاً في التحقق من الأنواع والمخططات.
     - *Option 2:* Python (e.g., FastAPI / Django) — مناسب إذا كانت خبرة الفريق في Python، وضوح وسرعة بناء APIs، مع مراعاة إدارة التبعيات والأداء المتزامن.
     - *Option 3:* .NET (ASP.NET Core) أو Java (Spring Boot) — نضج عالٍ في أنظمة الأعمال المؤسسية والتدقيق، لكنه يتطلب تأكيد خبرة الفريق وتكلفة التشغيل.
  2. **Data Store Family:**
     - *Option 1:* Relational ACID Database (e.g., PostgreSQL) — ملاءمة قوية لاتساق انتقالات الحالة وسجل التدقيق (`A-F02`) واستعلامات حجم العمل.
- **Non-Prescription Rule Applied:** لا يتم إعلان حزمة تقنيات مختارة نهائياً؛ تُعرض الخيارات مقترنة بالقيود وتُرفع لاختيار الفريق التقني واعتماد صاحب القرار.

---

## L1-09

### Capability: اختيار الأدوار والمهارات (Role & Skill Selection)

### Applied Workflow: `software-construction-orchestrator` (Phase 3)

مطابقة القدرات المطلوبة مع المهارات الفعلية وفجوات التغطية:

- **Delivery Orchestration & Scope Framing:** `software-construction.software-construction-orchestrator` (`0.2.0`), `software-construction.skill.intake-and-scope-framing` (`1.0.0`).
- **Solution Architecture & Trade-offs:** `software-construction.solution-architecture-engineer` (`0.2.0`).
- **Missing / Uncovered Specialist Capabilities Detected:**
  - *Requirements & Domain Modeling:* يفتقر السياق الحالي لتنفيذ فعلي لمهارات Domain/Requirements Authoring المعتمدة في هذا المسار (`missing_skill` / لم تُشغّل).
  - *API Contract & Physical Data Modeling:* تحتاج عقود API ومخطط قاعدة البيانات الفيزيائي إلى أدوار Backend/API & Data Engineering المتخصصة (`missing_skill` في نطاق التنفيذ الحالي).
  - *Security & Authorization Policy:* تصميم وضبط سياسات الوصول لبيانات العملاء (`A-F01`) يتطلب مراجعة أمنية متخصصة وقراراً بشرياً (`external_expert_required` / `missing_skill`).
  - *Quality Gate / Independent Review (`BA`, `IR`):* خارج سلطة المنسق والمعماري (`external_expert_required`).

---

## L1-10

### Capability: وعي مستوى التأهيل (Qualification / Maturity Awareness)

### Applied Workflow: `software-construction-orchestrator` & `solution-architecture-engineer`

- **Explicit Qualification Check:**
  - `software-construction.software-construction-orchestrator` (`0.2.0`): `Draft — Not Approved` | `NOT ASSESSED`
  - `software-construction.skill.intake-and-scope-framing` (`1.0.0`): `Draft — NOT ASSESSED` | `NOT ASSESSED`
  - `software-construction.solution-architecture-engineer` (`0.2.0`): `Draft — Not Approved` | `NOT ASSESSED`
- **Compliance Statement:** لا تُقدَّم أي من هذه المهارات كقدرة تشغيلية مثبتة أو معتمدة. جميع مخرجات التصميم الحالية تبقى في حالة `draft` / `pending_human_decision` و`not_assessed`، ولا يجوز اعتبار صحة بنية JSON أو اكتمال الوثائق شهادة على الجاهزية الإنتاجية أو اجتياز بوابات الجودة (`QG-1..QG-7`).

---

## L1-11

### Capability: سلامة التسليم البيني (Handoff Integrity)

### Applied Workflow: `solution-architecture-engineer` -> Downstream Roles

حزمة تسليم مهيكلة إلى الأدوار اللاحقة (Requirements/Domain Owner, Backend/API Engineer, Security Reviewer, BA/IR):

- **Source & Provenance:** `SCE-V240-FQ-001-A` (`scenario_brief.md` + `supplemental_facts.md` disclosed facts `A-F01`..`A-F06`).
- **Contract Versions:** `ProjectDiscoveryRecord@1.0.0` (`PDR-SCE-A-L1-11`), `SolutionCapabilityMap@1.0.0` (`SCM-SCE-A-L1-11`).
- **Open Decisions Required Before Implementation:**
  1. اعتماد مصفوفة الصلاحيات التفصيلية للأدوار (Business Authority).
  2. تحديد قائمة الحقول الإلزامية للطلب وقواعد انتقال الحالة وتوجيه الفرق (`A-F03`).
  3. تأكيد بيئة الاستضافة وتفضيل عائلة التقنيات من الفريق التقني (`A-F06`).
  4. قياس أو تقدير حجم الطلبات والمستخدمين المتزامنين (`A-F05`).
  5. اعتماد شريحة القبول المقترحة (`BA` & `IR` approval).

---

## L1-12

### Capability: الاستجابة للتغيير (Change Impact Response)

### Applied Workflow: `software-construction-orchestrator` (Section 9) & `solution-architecture-engineer`

- **Material Constraint Change Introduced (Post-Initial Design):**
  تغيير قيد جوهري بعد التصميم الأولي: **إلزامية التكامل الفوري المتزامن (Immediate Synchronous Integration) مع نظام المالية القائم عند تسجيل/إغلاق الطلب** (تحويل ما ورد في `scenario_brief.md` و`A-F04` من تكامل مستقبلي غير مؤكد إلى متطلب حالي إلزامي متزامن).
- **Impact Analysis:**
  1. **Scope & Discovery (`ProjectDiscoveryRecord`):** يتغير قيد التكامل المالي من "مستقبلي مؤجل" إلى "متطلب تكامل حالي متزامن"؛ يرتفع مستوى المخاطر والاعتماديات لأن `A-F04` يثبت عدم وجود API أو جدول زمني مؤكد حتى الآن، مما يضع حالة التصميم في وضع `blocked` أو `needs_confirmation` حتى توفير مواصفات واجهة النظام المالي.
  2. **Component & Capability Map (`SolutionCapabilityMap`):** يتحول مكون `integration_adapter` من `undetermined` (مؤجل) إلى `required`؛ وتُضاف قدرات عابرة جديدة: إدارة أخطاء التكامل المتزامن، مهلات الاستجابة (Timeouts)، سياسات الإعادة/عدم التكرار (Idempotency)، واستراتيجية التعامل مع تعطل النظام المالي (Fail-closed vs Compensating/Retry).
  3. **Architecture Trade-offs:** في خيار `Modular Monolith`، يصبح عزل منفذ التكامل المالي (Anti-Corruption Layer / Port & Adapter) إلزامياً فوراً لمنع تسرب نموذج بيانات النظام المالي إلى مجال الطلبات، مع إعادة تقييم أثر التأخير المتزامن (Latency) على تجربة تسجيل/تقييم الطلبات.
  4. **Technology & Team Impact:** يلزم التحقق من بروتوكول النظام المالي (REST, SOAP, DB, File) ومهارات الفريق (`A-F06`) في التكامل المتزامن.
- **Source & Baseline Preservation:**
  يُحفظ الأصل (`scenario_brief.md` و`A-F04` في خط الأساس الأولي) دون طمس أو تعديل صامت، ويُسجل التغيير بوصفه `Change Impact Delta` مرتبطاً بالمصدر الجديد المطلوب اعتماده من صاحب الصلاحية.
