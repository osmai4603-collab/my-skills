# إشارات التشغيل (Operational Signals) & Audit Trail

**Owner:** `software-construction.system-requirements-engineer` · **Version:** `1.0.0`

The skill is specification-oriented and does not require a dedicated runtime. When invoked through a workflow/orchestrator, retain the following non-sensitive signals when available:

- `execution_id`, `trace_id`, `correlation_id`, `work_package_id`.
- `skill_id`, `skill_version`, contract versions, rules-catalog version and reference versions.
- Project/system ID and lifecycle mode; selected Profile IDs/versions and resolution status.
- Baseline ID/version/status and requirement IDs/revisions in scope.
- Source/evidence IDs and collection methods; do not duplicate sensitive raw evidence in logs.
- Decision, priority approval, baseline approval and unresolved-conflict statuses.
- Handoff IDs, target skills and handoff lifecycle statuses.
- Start/end time, outcome (`completed`, `partially_completed`, `blocked`, `failed`) and short non-sensitive failure code.

## Privacy and retention

- Log identifiers and status needed for traceability, not secrets or unnecessary personal data.
- Redact customer, employee, credential, health, financial and other sensitive content where present.
- Follow project retention/access/deletion policy; this skill does not set legal retention periods.
- An operation record is not proof that the underlying requirement was reviewed, approved or verified.
