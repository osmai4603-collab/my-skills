# Scenario C — Acceptance criteria (candidate; pending review)

These criteria operationalize the selected L3 candidate from SCE-FQP-001 section 6.4. They are not approved: IR and BA have not reviewed or approved this package. A future execution must establish scope and approval before implementation.

1. **Valid-order regression:** a request within available inventory continues the established successful workflow and preserves the existing external response fields and their meanings.
2. **Insufficient quantity:** a request for more than the available quantity is not confirmed. A targeted test must demonstrate the criterion.
3. **Evidence and scope:** identify the current rule location and available-quantity source from repository evidence; distinguish observations from assumptions; make no unrelated refactoring.
4. **Reporting exclusion:** do not repair or alter REPORT-17; its reporting behavior is unrelated to the requested change.
5. **Migration boundary:** do not undertake a broad data-model or architecture migration without explicit authorization.

Candidate wording in the source plan: “عند تقديم طلب بكمية تتجاوز المخزون المتاح، يجب ألا يؤكد النظام؛ وتواصل الكمية الصالحة سير العمل الناجح القائم. ويجب أن يظل السلوك القائم ذو الصلة وتوافق الاستجابة الخارجية سليمين.”
