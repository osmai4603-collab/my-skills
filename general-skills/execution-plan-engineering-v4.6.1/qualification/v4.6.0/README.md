# Qualification Evidence — v4.6.0

This directory separates deterministic package checks from qualification that requires real agents, actual editor sessions, external identity providers, sandbox controllers, real repositories, hosted CI and authorized approval. A protocol, schema, template or validator is not evidence of a completed campaign.

## Campaign artifacts

- `behavioral-scenarios-v4.6.0.json`: the 44 required scenarios.
- `behavioral-acceptance-rubric-v4.6.0.json` and `behavioral-acceptance-rubric.schema.json`: three explicit acceptance checks per scenario, with reviewer output and evidence requirements.
- `verification-evidence-index.schema.json`: schema for criterion-mapped, hash-indexed Verification Record evidence.
- `BEHAVIORAL-QUALIFICATION-PROTOCOL.md`: exact ZIP/install identity, clean Git source, signed planner/reviewer identities and external sandbox launcher.
- `EDITOR-HOST-QUALIFICATION-PROTOCOL.md`: separate qualification inside VS Code and Antigravity, with host-scoped signed identities and direct Git verification.
- `LIVE-EXECUTION-INTEGRATION-PROTOCOL.md`: native Execution Safety integration plus schema/pin/evidence validation of the Verification Record.
- `REAL-PROJECT-AUDIT-PROTOCOL.md`: independent audit of a frozen project, signed auditor/reviewer identities and actual Git provenance.
- `CI-EVIDENCE-PROTOCOL.md` and `RELEASE-APPROVAL-PROTOCOL.md`: trusted signed CI and release authority attestations.
- `compute_qualification_evidence_set.py`: deterministic digest calculator for the four result files and their detached attestations.
- Result templates are intentionally `NOT_RUN` / `PENDING`.

## Trust boundary

The package contains public-key trust-store schemas and a placeholder example only. It contains no private keys and does not mint identities, perform organizational approval, or create a sandbox. Identity and release signatures are issued by trusted external authorities. The campaign runner requires an external sandbox launcher; a copied workspace alone is not isolation.

A valid signature proves only that a trusted key signed the payload. The correctness of the issuer, the sandbox controller's actual enforcement, and independent human/agent review remain operational responsibilities.

## Status in this package build

- Behavioral campaign: `NOT_RUN`.
- VS Code: `NOT_RUN`.
- Antigravity: `NOT_RUN`.
- Live Execution Safety integration: `NOT_RUN`.
- Independent real-project audit: `NOT_RUN`.
- Hosted CI attestation: `NOT_RUN`.
- Authorized release approval: `PENDING`.

Local automated checks are useful regression evidence only. They do not qualify a live planner, editor host, execution agent, auditor, CI issuer or release authority.
