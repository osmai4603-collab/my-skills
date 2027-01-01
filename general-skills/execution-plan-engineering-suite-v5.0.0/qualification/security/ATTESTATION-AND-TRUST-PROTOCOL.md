# Signed Attestation and Trust Protocol — v1.0.0

## Purpose

v4.5.0 distinguishes an identity string from a cryptographically verified identity claim. A campaign PASS is not accepted on names alone. The responsible identity provider, runner controller, CI attestor or release authority must issue a signed envelope.

## Signed envelope

Every envelope has a `payload` and `signature`. The signature is Ed25519 over canonical UTF-8 JSON (`sort_keys=true`, separators `,` and `:`, `ensure_ascii=false`) of the payload object only. The `signature` object contains `algorithm: Ed25519`, `key_id` and Base64 `value`.

Payloads require `schema_version: 1.0.0`, `attestation_type`, timezone-aware `issued_at` and `expires_at`. The public trust store lists public keys, validity and `trusted_for` attestation types. Private keys MUST remain in an external secret manager or hardware-backed key store and MUST NOT be included in this package or campaign artifact.

## Identity claims

`IDENTITY` payloads require `subject.identity`, `subject.principal_id`, `subject.session_id`, and `subject.role`, plus `scope.campaign_id`, `scope.package_sha256`, and `scope.repository_commit`. The verifier checks signature, key purpose, validity, all scope pins, and identity string consistency. Agent and reviewer must have different principal IDs and session IDs. This establishes that the trusted issuer attested distinct principals/sessions; it does not independently prove human intent or organizational independence beyond the issuer's identity governance.

## Isolation claims

`EXECUTION_ISOLATION` payloads describe the externally enforced boundary: `scope.campaign_id`, `scope.package_sha256`, `scope.repository_commit`, `isolation.mode` (`CONTAINER` or `OS_SANDBOX`), `network_policy: DENY`, `workspace_write_scope: SCENARIO_WORKSPACE_ONLY`, `process_tree_termination: true`, and `runtime_id`. The attestation must be signed by a trusted host-controller key. Process-group termination implemented by the campaign runner is defense in depth; it is not a replacement for OS/container isolation.

## CI and release

`QUALIFICATION_RESULT` binds the exact result-file SHA-256, result type/status, package digest, repository commit and campaign ID (except the merged two-host editor result). It must be signed by a third independent `QUALIFICATION_REVIEWER`, distinct from the campaign agent and reviewer by principal and session. `CI_RUN` binds workflow name, immutable run URL, commit SHA, success conclusion, exact package SHA-256 and `qualification_evidence_set_sha256`. `RELEASE_APPROVAL` binds approver identity, authority reference, decision, package digest, qualification-report digest, evidence-set digest and approval time. The signed release subject identity/principal/session must match the authorized approver and be independent from every campaign participant and result attestor. A URL or signature reference without cryptographic verification is insufficient.

## Key rotation and revocation

Maintain the trust store outside the package and preserve the exact trust-store SHA-256 used for each release decision alongside the qualification evidence set. Rotate keys before expiry. Revoked keys must be removed from the effective trust store; historical signatures remain verifiable only against a retained, time-bounded historical trust snapshot and revocation record.

## Limits

A valid signature proves that the corresponding trusted private key signed the payload. It does not prove that the signer observed the real world correctly, that the campaign was honestly performed, or that an external provider has strong identity proofing. Those remain responsibilities of the trusted issuer and independent release authority.


## Example trust-store safety

`trust-store.example.json` contains a syntactically valid, randomly generated public key identified as `EXAMPLE-ONLY-NOT-TRUSTED`. Its private key is not distributed. It exists only to demonstrate the file shape and parser behavior. Never use this example key as an operational trust anchor; provision a new keypair through the organization's trusted identity or release authority, distribute only the verified public key, and protect the private key outside the skill package.
