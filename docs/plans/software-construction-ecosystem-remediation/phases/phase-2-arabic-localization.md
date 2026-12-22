# المرحلة 2 (`P2`): تعريب المهارات الـ14 مع الحفاظ على الهوية والمصطلحات والمحتوى

- **الهدف:** تحويل جميع المهارات الـ14 ومحتوياتها المرجعية والاختبارية والتقييمية إلى اللغة العربية الفصحى التقنية، بما يتوافق مع لغة `SKL-STD-001 v1.2.0`، **مع الحفاظ التام على هوية كل مهارة وحدودها والمصطلحات التقنية الإنجليزية ومفاتيح العقود**.
- **المتطلبات المغطاة:** `REQ-014`, `REQ-015`, `REQ-016`, `REQ-017`
- **الاعتماديات:** تعتمد على اكتمال توحيد البنية في `P1-05` حتى لا يُعرب محتوى غير موحد أو قبل ترحيل `Profiles`.

---

## ضوابط التعريب الإلزامية

1. **لغة العرض:** العربية الفصحى التقنية الواضحة والدقيقة (على غرار `SKL-STD-001 v1.2.0`).
2. **الحفاظ على الهوية:** لكل مهارة اسمها الرسمي (`skill_id`)، و`Archetype`، وحدود مسؤوليتها، وما تملكه وما لا تملكه؛ لا تُدمج أو تُخفف أي حدود أثناء الترجمة.
3. **المصطلحات التقنية الإنجليزية:** تبقى المصطلحات التقنية القياسية بالإنجليزية أو بصيغتها المزدوجة المعتمدة في المعجم (مثل: `Bounded Context`, `Domain Event`, `ChangeSet`, `ValidationResult`, `Handoff`, `Quality Gate / QG-1..7`, `OpenAPI`, `Idempotency`, `Saga`, `Dead Letter Queue`, `SLI/SLO`, `RBAC`, `SBOM`, `DAG`, `Context Profile`).
4. **العقود والمعرفات البرمجية:** لا تُترجم أسماء حقول `JSON/YAML`، ولا معرفات القواعد (`ARC-01`, `REQ-01`...)، ولا معرفات الاختبارات (`BE-AT-01`...)، ولا أسماء الملفات والمسارات، ولا نصوص الكود البرمجي.

---

## المهام

### `P2-01` — اعتماد معجم المصطلحات التقنية وسياسة التعريب

- **المتطلبات:** `REQ-014`
- **الاعتماديات:** `P1-05` (`CONTRACT`)
- **المخرجات المتوقعة:** `software-construction-ecosystem/docs/ARABIC_LOCALIZATION_GLOSSARY.md`
- **معايير القبول:** `AC-014` (اعتماد المعجم وقائمة المصطلحات الثابتة وقواعد حماية مفاتيح العقود).
- **المالك:** `Standard Owner` | **الموجة:** `WAVE-005` (`SEQUENTIAL_REQUIRED`)

### `P2-02` — تعريب `SKILL.md` و`README.md` للمهارات السبعة الأولى

- **النطاق:** `system-requirements-engineer`, `domain-modeling-engineer`, `solution-architecture-engineer`, `data-architecture-engineer`, `api-integration-contract-engineer`, `backend-construction-engineer`, `frontend-construction-engineer`.
- **المتطلبات:** `REQ-015`
- **الاعتماديات:** `P2-01` (`CONTRACT`)
- **معايير القبول:** `AC-015` (تطابق المحتوى الدلالي والالتزام بالمعجم وحفظ الهوية).
- **المالك:** `Localization & Skill Owners (Group A)` | **الموجة:** `WAVE-006` (`PARALLEL_CANDIDATE`)

### `P2-03` — تعريب `SKILL.md` و`README.md` للمهارات السبع الثانية

- **النطاق:** `ux-ui-design-engineer`, `system-integration-engineer`, `quality-engineering`, `security-engineering`, `platform-delivery-engineering`, `observability-operations-engineering`, `software-construction-orchestrator`.
- **المتطلبات:** `REQ-015`
- **الاعتماديات:** `P2-01` (`CONTRACT`)
- **معايير القبول:** `AC-033` (تطابق المحتوى الدلالي والالتزام بالمعجم وحفظ الهوية).
- **المالك:** `Localization & Skill Owners (Group B)` | **الموجة:** `WAVE-006` (`PARALLEL_CANDIDATE`)

### `P2-04` — تعريب المراجع والقوالب والاختبارات والتقييمات للمهارات السبعة الأولى

- **النطاق:** مجلدات `references/`, `templates/`, `tests/`, `evaluations/`, `security/`, `docs/` للمهارات السبع الأولى.
- **المتطلبات:** `REQ-016`
- **الاعتماديات:** `P2-02` (`CONTRACT`)
- **معايير القبول:** `AC-016` (تطابق أعداد القواعد والسيناريوهات والمعرفات 100%).
- **المالك:** `Localization & Skill Owners (Group A)` | **الموجة:** `WAVE-007` (`PARALLEL_CANDIDATE`)

### `P2-05` — تعريب المراجع والقوالب والاختبارات والتقييمات للمهارات السبع الثانية

- **النطاق:** مجلدات `references/`, `templates/`, `tests/`, `evaluations/`, `security/`, `docs/` للمهارات السبع الثانية.
- **المتطلبات:** `REQ-016`
- **الاعتماديات:** `P2-03` (`CONTRACT`)
- **معايير القبول:** `AC-034` (تطابق أعداد القواعد والسيناريوهات والمعرفات 100%).
- **المالك:** `Localization & Skill Owners (Group B)` | **الموجة:** `WAVE-007` (`PARALLEL_CANDIDATE`)

### `P2-06` — مراجعة الجودة اللغوية والاصطلاحية واجتياز مدقق الروابط بعد التعريب

- **المتطلبات:** `REQ-017`
- **الاعتماديات:** `P2-04`, `P2-05` (`TECHNICAL`)
- **المخرجات المتوقعة:** `software-construction-ecosystem/docs/ARABIC_LOCALIZATION_QA_REPORT.md`
- **خطوات التنفيذ:**
  1. التحقق الآلي من أن عدد القواعد والسيناريوهات ومعرفاتها قبل وبعد التعريب متطابق 100%.
  2. تشغيل فحص الروابط والمخططات للتأكد من عدم كسر أي رابط نسبي أو مرساة Markdown (`#anchor`).
  3. مراجعة عينة ممثلة من كل مهارة للتحقق من اتساق المصطلحات مع `ARABIC_LOCALIZATION_GLOSSARY.md`.
- **معايير القبول:** `AC-017`.
- **المالك:** `Domain Reviewer / Standard Owner` | **الموجة:** `WAVE-008` (`SEQUENTIAL_REQUIRED`)
