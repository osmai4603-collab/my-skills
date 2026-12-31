# External CI Evidence Protocol — v4.4.0

The hosted workflow runs package-local checks, builds and validates the immutable distribution ZIP, and emits a CI evidence candidate. The candidate file is not itself proof of the remote outcome.

A trusted CI attestor must issue a signed `CI_RUN` envelope with role `CI_ATTESTOR`, binding:

- `scope.package_sha256` — exact v4.4.0 distribution ZIP digest;
- `scope.qualification_evidence_set_sha256` — deterministic digest from `compute_qualification_evidence_set.py` over the four exact result JSON files and their detached signatures;
- `ci.workflow_name` and `ci.workflow_run_url` — immutable hosted run identity;
- `ci.commit_sha` — exact source commit;
- `ci.conclusion: success`.

The CI evidence JSON also includes the same `qualification_evidence_set_sha256` value. The campaign evidence JSON includes a `ci_attestation` reference with a path relative to that JSON file and its SHA-256. `validate_release_readiness.py` verifies the signature, trusted-key purpose, expiry, and all claim matches. Merely supplying an HTTPS URL, a success string, or a `signature_reference` is insufficient.

Generate a local candidate with `collect_ci_evidence.py --qualification-evidence-set-sha256 <digest>`; the candidate is unsigned. The actual CI issuer and trust store are managed outside this package. PR workflows do not qualify as release CI.


## Detached qualification-result binding (v4.4.0)

A completed qualification result must be accompanied by a detached Ed25519 attestation over the exact result-file bytes. The attestation type is `QUALIFICATION_RESULT` and the signer role is `QUALIFICATION_REVIEWER`. The signer must be independent from every agent and campaign reviewer (distinct principal and session). Create it with `execution-plan-engineering/validation/sign_qualification_result.py`; keep the private key outside the repository and distribution package. The trust store must explicitly authorize the public key for `QUALIFICATION_RESULT`.

Release readiness requires four result attestations: behavioral, editor-host, live Execution Safety integration, and real-project audit. The release validator computes a canonical `qualification_evidence_set_sha256` over the four result hashes and their detached-attestation hashes. External CI evidence and the authorized release-approval attestation must both bind that exact digest. Template values are intentionally null and are not release evidence.
