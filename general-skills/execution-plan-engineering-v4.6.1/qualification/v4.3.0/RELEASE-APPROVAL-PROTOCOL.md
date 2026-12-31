# Authorized Release Approval Protocol — v4.3.0

The builder, planner agent, executor and auditor cannot grant release approval merely by producing a report. The designated Release Approver must review: package SHA-256, local release checks, behavioral campaign, both editor-host campaigns, live execution integration, real-project audit, unresolved findings, and deployment constraints.

The approver completes `release-approval-template.json` using `approval_status: APPROVED`, `decision: RELEASE`, their actual identity, authority reference, timezone-aware `approved_at`, exact distribution ZIP `package_sha256`, exact `qualification_report_sha256`, and a verifiable signature or approval-record reference. The approval must identify the same package ZIP used by all campaigns. The approver must be independent from the planner, execution agent, scenario reviewer, editor agents and project auditor/reviewer. Do not create a name, signature, authority reference or timestamp on behalf of the approver.

Run `validate_release_readiness.py` with all campaign records, external CI JSON, the final qualification report and the package ZIP SHA-256. The script only reports readiness for formal board review; it does not itself grant release approval. Until this record is completed and independently verified, package status must remain `DRAFT / NOT QUALIFIED`.
