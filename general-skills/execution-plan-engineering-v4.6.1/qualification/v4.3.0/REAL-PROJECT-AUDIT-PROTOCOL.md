# Independent Real-Project Audit Protocol — v4.3.0

**Status at build: NOT RUN.**

Select a real project plan that has a frozen manifest and complete version-pinned contracts. Record `skill_package_sha256` as the SHA-256 of the exact v4.3.0 distribution ZIP used by the auditor; it must match every other qualification campaign and the final approval record. An auditor identity and review authority must be independent of the planner and executor.

The auditor must inspect the actual repository and plan, cover every active WorkPackage, Execution Contract and Verification Contract, execute all 12 TCA audit checks, report findings with severity and remediation, and hash every evidence artifact. The report must identify the exact plan manifest SHA-256 and repository commit. Any change to the frozen manifest invalidates the audit snapshot and requires a new audit.

Use `validate_tca_audit_report.py` to validate the report structure and evidence links. The validator does not determine whether the auditor's substantive accounting, architectural, security, or business judgment is correct; that remains the independent reviewer's responsibility.
