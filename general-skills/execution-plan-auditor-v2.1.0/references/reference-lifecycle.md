# Reference Lifecycle — v2.1.0

- Keep planner and shared-contract versions pinned in the compatibility profile.
- Recheck compatibility when planner version, manifest schema, handoff contract or risk matrix changes.
- Changes to mandatory criteria, gate mapping, report schema, severity/blocking semantics or readiness rules require MAJOR versioning and independent review.
- Changes to criterion wording or verification guidance require catalog version updates and impacted scenario regression.
- Retain prior reports and hashes so change-impact reviews can reproduce the baseline.
- Do not silently rewrite historical evidence to match a later catalog or policy.
