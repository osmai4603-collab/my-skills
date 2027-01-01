# المرحلة `P2` — توصيف قدرات المضيف وحملة التأهيل Q4

- **العودة إلى الفهرس:** [README.md](../README.md)
- **المرحلة السابقة:** [P1](P1-instruction-and-local-verification.md) | **المرحلة التالية:** [P3](P3-q5-real-project-and-q6-security.md)
- **هدف المرحلة:** إثبات قدرات المضيف الفعلية وتشغيل دورة أدوار مستقلة حقيقية مع التحقق من الأقفال والاستعادة.
- **المتطلبات المغطاة:** `REQ-002`, `REQ-003`
- **شروط الدخول:** اكتمال المرحلة `P1` وتحديد المضيف المستهدف (`DEC-001`).
- **شروط الخروج:** وجود `Host Capability Profile` موثق بالأدلة ونجاح حملة `Q4` بأدوار منفصلة.

## حزم العمل (`WorkPackages`)

### `P2-01` — قياس وتوثيق `Host Capability Profile` الفعلي للمضيف

- **المشكلة/الفجوة:** ملفات الأمثلة الحالية لا تثبت قدرات المضيف الفعلية ولا تصلح لفتح `Coordination Session`.
- **الهدف:** قياس قدرات المضيف المستهدف وتوثيقها بأدلة قابلة للتحقق.
- **المتطلبات:** `REQ-002`
- **النطاق المشمول / المستبعد:** يشمل القدرات العشر في `host-capability-profile.schema.json`؛ يستبعد تطوير runtime أو scheduler جديد.
- **المسارات المملوكة (`owned_paths`):**
  - `general-skills/execution-plan-engineering-suite-v5.0.0/qualification-evidence/v5.0.0-release-candidate/02-host-profiles/`
- **الاعتماديات:** `P1-02` (`APPROVAL`)
- **معايير القبول (`AC-...`):**
  - `AC-003`: تسجيل كل قدرة من القدرات العشر مع دليل قياس فعلي واجتياز `validate_coordination.py` دون أخطاء.
- **التوازي والمخاطر:** `SEQUENTIAL_REQUIRED` | الخطر: `RISK-002` (`HIGH`)
- **الحالة:** `NOT_STARTED`

### `P2-02` — تنفيذ حملة تأهيل Q4 على Agent Host بأدوار مستقلة

- **المشكلة/الفجوة:** لم يتم إثبات تشغيل وكلاء مستقلين (`Planner`, `Executor`, `Verifier`, `Acceptance Owner`) أو استعادة الجلسة بعد الانقطاع.
- **الهدف:** تنفيذ سيناريو Q4 فعلي على المضيف الموثق مع التحقق من الهوية، الأقفال، وسجل الأحداث والاستعادة.
- **المتطلبات:** `REQ-003`
- **النطاق المشمول / المستبعد:** يشمل فصل الأدوار، تعارض `Resource Lease`، واستعادة الانقطاع؛ يستبعد المشروع المرجعي `Q5`.
- **المسارات المملوكة (`owned_paths`):**
  - `general-skills/execution-plan-engineering-suite-v5.0.0/qualification-evidence/v5.0.0-release-candidate/03-q4-agent-host/`
- **الاعتماديات:** `P2-01` (`CONTRACT`)
- **معايير القبول (`AC-...`):**
  - `AC-004`: اكتمال جلسة Q4 بأدوار منفصلة الهوية مع اجتياز `validate_coordination.py` و`validate_completion_decision.py` وتوثيق استعادة آمنة لحدث `UNKNOWN`.
- **التوازي والمخاطر:** `SEQUENTIAL_REQUIRED` | المخاطر: `RISK-002` (`HIGH`), `RISK-003` (`HIGH`)
- **الحالة:** `NOT_STARTED`
