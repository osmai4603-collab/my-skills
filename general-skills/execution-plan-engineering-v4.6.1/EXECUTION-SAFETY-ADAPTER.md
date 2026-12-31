# Native TCA Integration — Execution Plan Engineering 4.5.0 / Execution Safety 3.4.0

**Status:** Implemented as an artifact-derived intake and validator; live agent execution qualification remains `NOT_RUN`.

## 1. Integration boundary

The primary integration path is `TCA Execution Intake 1.1.0`. It is derived from one approved WorkPackage revision and one approved Execution Contract revision. It is not a new authority source and never grants execution permission.

The only valid authorization values in the intake are:

- `execution_authorized: false`
- `authority_expansion_permitted: false`

Execution Safety performs its own repository and environment preflight, checks ownership and concurrency, runs its own execution gates and approval controls, then creates an Execution Record 1.1.0. It must not create a Verification Record or Completion Decision.

## 2. Derivation and source binding

Generate the intake from the plan bundle:

```bash
python execution-plan-engineering/validation/validate_execution_intake.py \
  <plan-root>/execution-plan.json \
  --work-package WP-ID \
  --execution-contract EC-ID \
  --output <intake.json>
```

The intake includes exact contract identities, projected execution constraints and source artifact references with SHA-256 hashes. Validate it from the Execution Safety package:

```bash
python execution-safety/validation/validate_tca_intake.py \
  <intake.json> --bundle-root <plan-root>
```

The validator checks:

1. JSON Schema conformance.
2. Exact immutable WorkPackage and Execution Contract references.
3. Source file presence, safe relative paths and current SHA-256 hashes.
4. Equality of every projected constraint field with the original source contract.
5. No unapproved `allowed_actions`, widened write scope or omitted protected resources.
6. No authorization grant in the derived intake.

A valid intake proves that the derived data matches the approved source contracts at validation time. It does not prove Git cleanliness, repository ownership, environment safety, approval authority or that the agent actually obeyed the contract while executing.

## 3. Fail-closed conditions

Execution Safety must block and report the exact cause when:

- a source contract or revision cannot be resolved;
- a source artifact is missing, outside the bundle root or has a hash mismatch;
- any projected field differs from its source;
- action permissions or write scope are broadened;
- a protected resource or prohibition is lost;
- preconditions or dependencies are not satisfied;
- any execution gate or required approval is missing.

Do not repair an intake manually. Regenerate it from the source plan after an authorized contract change.

## 4. Execution result boundary

After actual execution, the Execution Safety agent records the exact WorkPackage and Execution Contract pins, attempt number, executor identity, outcome, actions, change set, output references, deviations, errors, recovery state and required idempotency data. Validate the record and output digests with:

```bash
python execution-safety/validation/validate_execution_record.py \
  <intake.json> <execution-record.json> --bundle-root <repository-root>
```

For a `SUCCEEDED` record, output artifacts must exist inside the repository root and have matching SHA-256 digests; the exact contract pins must match the intake; action history and timing must be present; actions must be in the exact allowed set and not prohibited; every change must respect allow/deny scope and permitted operations; required outputs must be present; unauthorized deviations and unresolved recovery are rejected. Approval-gated actions require the corresponding `approval_ref` in `approval_refs`; explicit scope expansion also requires the handoff approval reference. These references provide traceability, not cryptographic proof of approval authority. A result is not a Verification Record and cannot authorize completion by itself.

## 5. v1.1 projection completeness

TCA Intake 1.1.0 now preserves the complete Execution Contract control surface needed by Execution Safety: executor constraints, dependency readiness, environment and tool requirements, execution strategy, resource constraints, approval gates, and the existing action/write/failure/retry/recovery constraints. The Execution Safety validator compares every projected field to the pinned source contract. The generator rejects path traversal, symlink escape and manifest-to-contract revision mismatches before reading the source file.

Execution Record validation now checks reported action strings against the exact `allowed_actions` set, rejects any explicitly prohibited action, checks each change-set path against write-scope allow/deny patterns and protected resources, enforces permitted operations, requires all declared mandatory outputs, and checks `approval_refs` for approval-gated actions and scope expansion. These checks validate consistency of the record with the approved contract; they do not independently observe the agent's actual runtime behavior.

## 6. Historical compatibility

Handoff Contract 2.1.0 remains available only for old plans or environments that cannot yet consume native TCA Intake. It is not treated as semantically equivalent to TCA. If an older Handoff cannot represent a source constraint, the adapter must fail closed. No claim is made that the legacy adapter passed ADP-001..010.

## 7. Qualification required

The following are implemented as validation interfaces but have not been run against live editor agents:

- source-to-intake preservation tests: automated tests included in this package;
- Git/environment preflight and actual execution in VS Code: `NOT_RUN`;
- Git/environment preflight and actual execution in Antigravity: `NOT_RUN`;
- interruption, recovery and idempotent retry on a live repository: `NOT_RUN`;
- independent review of produced execution records: `NOT_RUN`.

Therefore this integration is **artifact-level validated, not operationally qualified**.
