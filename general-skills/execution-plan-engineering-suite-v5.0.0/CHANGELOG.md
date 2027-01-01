# Changelog

## 5.0.0 — 2027-01-01

### Added
- Host-neutral coordination protocol and schemas for sessions, assignments, events, resource leases, host capabilities, and recovery snapshots.
- Semantic coordination validator for hash-chain integrity, idempotency uniqueness, identity separation, unsafe paths, overlapping leases, and recovery retry safety.
- Standalone Completion Decision validator bound to exact Verification Record bytes.
- Q1–Q7 independent qualification framework.

### Changed
- Current Verification Record upgraded to 2.0.0; it records verification only and no longer contains acceptance decisions.
- Inter-Skill Handoff upgraded to 3.0.0 with explicit WorkPackage revision binding.
- Lifecycle CLI requires standalone validated decisions for acceptance closure and post-execution review.
- Package/skill/registry identity upgraded to 5.0.0; current contract registry relocated to `shared/CONTRACT-REGISTRY-v5.0.0.json`.
- Current skill instructions consistently use `work_package_id`; older task-based artifacts remain historical only.

### Security and governance
- Explicit distinction between recorded leases and host-enforced locks.
- UNKNOWN side-effect outcomes block retries until reconciled.
- HIGH Assurance and production approval remain external qualification gates.

### Not claimed
- No dedicated Runtime, scheduler, or agent dispatcher is implemented by this package.
- No live independent agent-host or real-project qualification has been executed by this build.
