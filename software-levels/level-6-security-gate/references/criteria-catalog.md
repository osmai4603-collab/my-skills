# Criteria Catalog — Level 6 Security Gate (QG-6)

Gate: **QG-6 — Security Gate**
Version: 1.0.0

All criteria are evaluated using the canonical contract in [`../../SHARED_CONTRACTS.md`](../../SHARED_CONTRACTS.md).

## SC-01 — MUST

**Criterion:** No exposed secrets/keys in repository, CI logs, or images (secrets scanning).

- **Normative level:** `MUST`
- **Primary source(s):** NIST SSDF (PS/PW); OWASP SAMM
- **Required evidence:** Secret scanner reports, pre-commit/CI config, remediation evidence
- **Pass signal:** Secret scan runs and reports zero unresolved leaks.
- **Fail signal:** Any unresolved secret/key leak in scoped assets.
- **Verification status options:** `Pass` / `Fail` / `Partial` / `Not Assessed` / `Blocked` / `Needs Verification` / `Waived` (SHOULD only, per shared contract).
- **Boundary note:** If evidence indicates ownership by another gate, record a referral per SHARED_CONTRACTS §7; do not double-count.

## SC-02 — MUST

**Criterion:** SAST and SCA run; no unmitigated Critical/High vulnerabilities.

- **Normative level:** `MUST`
- **Primary source(s):** NIST SSDF (PW/RV); OWASP SAMM
- **Required evidence:** SAST/SCA reports, triage records, fix/waiver evidence
- **Pass signal:** Critical/High findings are fixed or formally waived with expiry and compensating controls.
- **Fail signal:** Open Critical/High vulnerability without approved waiver.
- **Verification status options:** `Pass` / `Fail` / `Partial` / `Not Assessed` / `Blocked` / `Needs Verification` / `Waived` (SHOULD only, per shared contract).
- **Boundary note:** If evidence indicates ownership by another gate, record a referral per SHARED_CONTRACTS §7; do not double-count.

## SC-03 — MUST

**Criterion:** Application controls meet target OWASP ASVS level (auth, access control, validation, crypto as applicable).

- **Normative level:** `MUST`
- **Primary source(s):** OWASP ASVS; NIST SSDF
- **Required evidence:** ASVS checklist/matrix, test evidence, control review
- **Pass signal:** Required ASVS controls for target level are verified.
- **Fail signal:** Missing required ASVS controls for target level.
- **Verification status options:** `Pass` / `Fail` / `Partial` / `Not Assessed` / `Blocked` / `Needs Verification` / `Waived` (SHOULD only, per shared contract).
- **Boundary note:** If evidence indicates ownership by another gate, record a referral per SHARED_CONTRACTS §7; do not double-count.

## SC-04 — SHOULD

**Criterion:** SBOM and build provenance/signing are produced for releases.

- **Normative level:** `SHOULD`
- **Primary source(s):** SLSA; NIST SSDF (PS)
- **Required evidence:** SBOM (CycloneDX/SPDX), provenance/attestation, signing records
- **Pass signal:** Release has SBOM and provenance evidence.
- **Fail signal:** No SBOM/provenance for release artifacts (SHOULD gap).
- **Verification status options:** `Pass` / `Fail` / `Partial` / `Not Assessed` / `Blocked` / `Needs Verification` / `Waived` (SHOULD only, per shared contract).
- **Boundary note:** If evidence indicates ownership by another gate, record a referral per SHARED_CONTRACTS §7; do not double-count.

## SC-05 — SHOULD

**Criterion:** Threat modeling is performed for sensitive features/components before implementation/release.

- **Normative level:** `SHOULD`
- **Primary source(s):** NIST SSDF (PW); OWASP SAMM
- **Required evidence:** Threat model (STRIDE or equivalent), mitigations, review record
- **Pass signal:** Sensitive scope has threat model and mitigation tracking.
- **Fail signal:** No threat model for sensitive scope (SHOULD gap; may block by policy for critical systems).
- **Verification status options:** `Pass` / `Fail` / `Partial` / `Not Assessed` / `Blocked` / `Needs Verification` / `Waived` (SHOULD only, per shared contract).
- **Boundary note:** If evidence indicates ownership by another gate, record a referral per SHARED_CONTRACTS §7; do not double-count.

## SC-06 — SHOULD

**Criterion:** DAST/penetration testing validates runtime resistance before major production release.

- **Normative level:** `SHOULD`
- **Primary source(s):** OWASP ASVS/WSTG; ISO/IEC 25010:2023 (Security)
- **Required evidence:** DAST report, pentest report, retest evidence
- **Pass signal:** Critical runtime findings are remediated/retested.
- **Fail signal:** No runtime security validation for major release (SHOULD gap).
- **Verification status options:** `Pass` / `Fail` / `Partial` / `Not Assessed` / `Blocked` / `Needs Verification` / `Waived` (SHOULD only, per shared contract).
- **Boundary note:** If evidence indicates ownership by another gate, record a referral per SHARED_CONTRACTS §7; do not double-count.
