# HISTORICAL / NOT VALID FOR v5.0.0 Q4

This folder contains **historical, pre-v5.0.0** agent-host plan/execution artifacts retained for context only.

**Do not count any file in this folder as Q4/Q5 evidence for Execution Plan Engineering Suite v5.0.0.**

Reasons (non-exhaustive):
- Verification records use `schema_version: "1.0.0"` and embed `completion_decision` inside the verification record, which does not satisfy the v5.0.0 contract (Verification Record 2.0.0 + separate Completion Decision).
- The artifacts are not tied to the v5.0.0 release-candidate package SHA-256 (`a86c006edad55995cbf34c1012a7ebea57878d8aec11e1e5d43c553beceef601`).
- Host identity/version, agent principal/session identity attestations, host tool traces/dispatch records, and live campaign binding are not evidenced here.
- The campaign structure does not satisfy the v5.0.0 four-role independent acceptance model required by `AGENT-HOST-INTEGRATION-PROTOCOL-v5.0.0.md`.

Use `qualification-evidence/v5.0.0-release-candidate/03-q4-agent-host/` for live v5.0.0 Q4 campaigns.
