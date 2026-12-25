# إشارات التقدم في نموذج المحرر

سجل الحقول التالية في Editor Workflow Ledger أو سجل الأدلة المرتبط:

- `workflow_id`, `plan_ref`, `work_package_ref`.
- `skill_id`, `skill_version`, `owner_role`.
- `editor`, `agent_or_operator`, `available_tools` عند الصلة.
- `baseline_ref`, `profile_resolution`, `source_refs`.
- `status`, `implementation_status`, `verification_status`, `handoff_status`.
- `artifact_refs`, `change_set_ref`, `validation_refs`, `approval_refs`.
- `blocker_refs`, `next_action`, `updated_by`, `updated_at`.
- `limitations` بما فيها الأدوات أو الأوامر التي لم تتوفر.

لا تسجل أسراراً أو بيانات شخصية غير لازمة. لا تسجل latency أو worker/dispatch metrics؛ فلا توجد طبقة Runtime في نموذج v2.4.0.
