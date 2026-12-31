# Authorized Release Approval Protocol — v4.4.0

The builder, planner, executor, auditor and campaign reviewer cannot approve the release. The designated Release Approver reviews the exact package, local checks, all qualification campaigns, CI attestation, unresolved findings and operational limitations.

The approver completes `release-approval-template.json`, then the authorized release authority signs a `RELEASE_APPROVAL` payload using a protected Ed25519 key. The payload must bind `scope.package_sha256`, `scope.qualification_report_sha256`, `approval.approver_identity`, `approval.authority_reference`, `approval.decision: RELEASE` and `approval.approved_at`. The result JSON includes `approval_attestation` path and SHA-256. The validator checks the signature against an external trust store and confirms the approver is not a campaign participant.

Example trust verification:

```bash
python execution-plan-engineering/validation/validate_release_readiness.py \
  --behavioral <behavioral-results.json> --behavioral-attestation <behavioral-result.sig> \
  --editors <editor-results.json> --editor-attestation <editor-result.sig> \
  --live-integration <live-results.json> --live-attestation <live-result.sig> \
  --real-audit <audit-results.json> --audit-attestation <audit-result.sig> \
  --ci-evidence <signed-ci-evidence.json> --approval <approval.json> \
  --trusted-keys <external-trust-store.json> \
  --package-zip dist/execution-plan-engineering-v4.4.0.zip \
  --package-sha256 <actual-zip-sha256> --qualification-report <final-report.md> \
  --real-project-root <clean-audited-git-checkout> \
  --editor-project-root <clean-editor-git-checkout> \
  --live-project-root <clean-live-integration-git-checkout>
```

Automated success means only `READY FOR FORMAL RELEASE BOARD DECISION`; this tool does not make the governance decision.


## Binding the complete qualification evidence set

The release approver must review the four completed result artifacts and their detached `QUALIFICATION_RESULT` attestations. `validate_release_readiness.py` computes a deterministic `qualification_evidence_set_sha256` from the exact SHA-256 digests of those eight files. The `RELEASE_APPROVAL` signed claims and approval JSON must include this same digest. The CI evidence document and its `CI_RUN` attestation must bind the same digest. A signature over package/report alone is insufficient because it would not bind the underlying qualification campaign outputs.
