# Criteria Catalog — Level 4 Technical Gate (QG-4)

Gate: **QG-4 — Technical Gate**
Version: 1.0.0

All criteria are evaluated using the canonical contract in [`../../SHARED_CONTRACTS.md`](../../SHARED_CONTRACTS.md).

## TC-01 — MUST

**Criterion:** Configuration and secrets are fully externalized from code and injected via environment/secret managers.

- **Normative level:** `MUST`
- **Primary source(s):** The Twelve-Factor App (Config); ISO/IEC/IEEE 12207
- **Required evidence:** Config files, env var usage, secret manager integration, repo secret scan support
- **Pass signal:** No environment-specific secrets/config hardcoded in code/images.
- **Fail signal:** Hardcoded secrets/config or environment coupling in source/build artifacts.
- **Verification status options:** `Pass` / `Fail` / `Partial` / `Not Assessed` / `Blocked` / `Needs Verification` / `Waived` (SHOULD only, per shared contract).
- **Boundary note:** If evidence indicates ownership by another gate, record a referral per SHARED_CONTRACTS §7; do not double-count.

## TC-02 — MUST

**Criterion:** Application is packaged as a reproducible/immutable build artifact or OCI image with deterministic identifier.

- **Normative level:** `MUST`
- **Primary source(s):** CNCF Cloud Native; Twelve-Factor (Build/Dependencies)
- **Required evidence:** Dockerfile/OCI build, image tags/digests, artifact registry records
- **Pass signal:** Same source build inputs produce traceable immutable artifact.
- **Fail signal:** Non-reproducible/manual build or mutable "latest"-only artifact without digest.
- **Verification status options:** `Pass` / `Fail` / `Partial` / `Not Assessed` / `Blocked` / `Needs Verification` / `Waived` (SHOULD only, per shared contract).
- **Boundary note:** If evidence indicates ownership by another gate, record a referral per SHARED_CONTRACTS §7; do not double-count.

## TC-03 — MUST

**Criterion:** Build, Release, and Run stages are strictly separated.

- **Normative level:** `MUST`
- **Primary source(s):** The Twelve-Factor App (Build, release, run)
- **Required evidence:** CI/CD pipeline definition, release manifests, runtime config injection
- **Pass signal:** Build produces artifact; release binds config; run executes release immutably.
- **Fail signal:** Pipeline merges build/runtime concerns or mutates artifacts in place.
- **Verification status options:** `Pass` / `Fail` / `Partial` / `Not Assessed` / `Blocked` / `Needs Verification` / `Waived` (SHOULD only, per shared contract).
- **Boundary note:** If evidence indicates ownership by another gate, record a referral per SHARED_CONTRACTS §7; do not double-count.

## TC-04 — MUST

**Criterion:** Infrastructure is declarative IaC and version-controlled.

- **Normative level:** `MUST`
- **Primary source(s):** CNCF; ISO/IEC/IEEE 12207
- **Required evidence:** Terraform/OpenTofu/Pulumi/Helm/K8s manifests in Git, IaC plan/review
- **Pass signal:** Environment provisioning is reproducible from versioned IaC.
- **Fail signal:** Manual infra drift or critical infra not represented in versioned IaC.
- **Verification status options:** `Pass` / `Fail` / `Partial` / `Not Assessed` / `Blocked` / `Needs Verification` / `Waived` (SHOULD only, per shared contract).
- **Boundary note:** If evidence indicates ownership by another gate, record a referral per SHARED_CONTRACTS §7; do not double-count.

## TC-05 — SHOULD

**Criterion:** Processes are stateless where required and support fast startup/graceful shutdown (SIGTERM).

- **Normative level:** `SHOULD`
- **Primary source(s):** The Twelve-Factor App (Processes/Disposability)
- **Required evidence:** Runtime code/config, SIGTERM handling, shutdown hooks, readiness/liveness
- **Pass signal:** Process can stop/start cleanly without corrupting in-flight work.
- **Fail signal:** No graceful shutdown or hidden local state causing unsafe deploys (SHOULD gap).
- **Verification status options:** `Pass` / `Fail` / `Partial` / `Not Assessed` / `Blocked` / `Needs Verification` / `Waived` (SHOULD only, per shared contract).
- **Boundary note:** If evidence indicates ownership by another gate, record a referral per SHARED_CONTRACTS §7; do not double-count.

## TC-06 — SHOULD

**Criterion:** Dev/Stage/Prod parity is maintained to minimize environment drift.

- **Normative level:** `SHOULD`
- **Primary source(s):** The Twelve-Factor App (Dev/prod parity)
- **Required evidence:** Environment manifests, service versions/backing services matrix
- **Pass signal:** Key backing services/versions are aligned across environments.
- **Fail signal:** Material parity gaps create unreproducible behavior (SHOULD gap).
- **Verification status options:** `Pass` / `Fail` / `Partial` / `Not Assessed` / `Blocked` / `Needs Verification` / `Waived` (SHOULD only, per shared contract).
- **Boundary note:** If evidence indicates ownership by another gate, record a referral per SHARED_CONTRACTS §7; do not double-count.
