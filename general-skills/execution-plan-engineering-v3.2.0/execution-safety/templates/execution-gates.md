# سجل بوابات سلامة التنفيذ

> هذه البوابات تخص سلامة تنفيذ مهمة بعد اعتماد الخطة. لا تخلطها مع بوابات جاهزية التخطيط `PG0–PG8` في مهارة
> `execution-plan-engineering`.

الحالات المسموحة: `NOT_RUN` و`PASS` و`FAIL` و`BLOCKED` و`NOT_APPLICABLE`.
`NOT_RUN` حالة ابتدائية وليست اجتيازًا. يجب تفسير `NOT_APPLICABLE` وتوثيق أساسه.

| Gate | الحالة | وقت الفحص | المنفذ | الأمر/الإجراء | رمز الخروج | مراجع الأدلة (`evidence_refs`) | القيود/الخطوة التالية |
| --- | --- | --- | --- | --- | --- | --- | --- |
| G0 Context | NOT_RUN | — | — | — | — | — | — |
| G1 Repository | NOT_RUN | — | — | — | — | — | — |
| G2 Ownership | NOT_RUN | — | — | — | — | — | — |
| G3 Risk | NOT_RUN | — | — | — | — | — | — |
| G4 Change | NOT_RUN | — | — | — | — | — | — |
| G5 Verification | NOT_RUN | — | — | — | — | — | — |
| G6 Independent Review | NOT_RUN | — | — | — | — | — | — |
| G7 Integration | NOT_RUN | — | — | — | — | — | — |
| G8 Handoff | NOT_RUN | — | — | — | — | — | — |

لا تسجل `PASS` إلا مع مراجع أدلة فعلية (`evidence_refs`) حديثة ومرتبطة بالمهمة ومعيار القبول، ويجب تسجيلها في عقد التسليم والتحقق منها بواسطة `validate_handoff.py`. إذا تغيرت الملفات أو البيئة أو التبعيات ذات الصلة، أعد
تقييم حداثة الأدلة.
