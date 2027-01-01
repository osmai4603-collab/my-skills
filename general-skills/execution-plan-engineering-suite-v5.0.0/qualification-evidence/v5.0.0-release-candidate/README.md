# v5.0.0 Release Candidate Qualification Evidence (Live Campaign)

This directory is the **only** location for live qualification evidence for:
- Package: `execution-plan-engineering-suite-v5.0.0.zip`
- SHA-256: `a86c006edad55995cbf34c1012a7ebea57878d8aec11e1e5d43c553beceef601`

## Status
- Phase A (qualification hygiene): STARTED in workspace (protocol marked historical; historical Q4 artifacts classified).
- Phase B (candidate pin): ZIP pinned by SHA-256; source commit/host measurements still required.
- Q4/Q5/Q6/Q7: NOT STARTED / NOT ASSESSED (no live evidence).

## Hard rules
- No evidence in this tree counts unless it references the pinned SHA-256 (or a formally superseding pin with impact assessment).
- Do not copy or cite `qualification-evidence/independent-agent-host/plan/` as v5.0.0 Q4 evidence (historical, schema-incompatible).
- Do not claim host capabilities marked `UNKNOWN`.
- Q3 simulation evidence is not a substitute for Q4/Q5.

## Next required inputs (blocking)
1. Source commit/build provenance for the pinned ZIP (`00-package-pin/source-commit.txt`).
2. Measured VS Code host profile + evidence refs (`02-host-profiles/vscode-host-profile.json`).
3. Measured Antigravity host profile + evidence refs (`02-host-profiles/antigravity-host-profile.json`).
4. Approved Q5 reference project (real multi-module repo, API+DB, isolated test data) and scope.
5. Named independent reviewer and authorized release approver (separate identities).

## What can be executed now
- Local Q1/Q2 revalidation against the pinned package (record raw outputs in `01-local-qualification/`).
- Host capability measurement collection (before any Q4 scenario run).
