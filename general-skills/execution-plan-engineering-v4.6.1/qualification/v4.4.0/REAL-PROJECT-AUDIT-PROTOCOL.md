# Independent Real-project Audit Protocol — v4.4.0

Select a real project and freeze its execution-plan bundle. Record the exact repository commit, clean working-tree state, manifest SHA-256 and package ZIP SHA-256. The independent auditor must inspect the frozen manifest and every active contract revision; the reviewer must be a distinct principal and session.

The evidence record must contain `campaign_id`, project identity, repository commit, frozen manifest path/hash, TCA audit report path/hash, auditor and reviewer identity strings, started/ended timestamps, and signed identity-attestation references (`auditor`, `reviewer`). The attestations must bind campaign ID, package digest and repository commit and use the roles `INDEPENDENT_AUDITOR` and `INDEPENDENT_REVIEWER`.

Validation requires `--repository-root` pointing to a clean Git checkout at the exact recorded commit. It independently validates the frozen manifest, audit report schema/semantics, report-to-manifest binding, evidence file digests and signed identities. The auditor cannot self-review or self-approve. `ACCEPTED_PENDING_RELEASE_APPROVAL` is not release approval.
