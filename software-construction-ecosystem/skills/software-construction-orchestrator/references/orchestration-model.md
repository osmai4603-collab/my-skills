# Orchestration Model — Graph, State and Scheduling

## 1. Model elements

- **Workflow Plan:** immutable intent and planned topology for a defined scope/version.
- **Workflow Run:** one execution attempt against a plan; multiple runs may reference the same plan.
- **WorkPackage:** bounded specialist assignment with a single primary owner.
- **Dependency Node:** WorkPackage or externally satisfied prerequisite.
- **Dependency Edge:** prerequisite relation (`hard`, `soft`, `synchronization`) with rationale and artifact refs.
- **Handoff:** explicit transfer of work context to a receiving skill; it does not transfer ownership of source artifacts.
- **Artifact Reference:** stable ID + version + owner + status + verification state.
- **Decision/Approval Reference:** authority and scope for a human decision or action.

## 2. Workflow run states

`planned → ready → running ↔ waiting → completed`

Additional terminal/partial states: `partially_completed`, `blocked`, `failed`, `cancelled`.

- `planned`: plan exists but prerequisites for execution may not be satisfied.
- `ready`: plan validated, authority and prerequisites satisfied for initial dispatch.
- `running`: one or more steps executing.
- `waiting`: execution paused for input, approval, handoff response or external dependency.
- `partially_completed`: at least one required branch completed, while another required branch failed/blocked/cancelled or remains incomplete at close.
- `completed`: all required branches meet declared completion criteria; no mandatory blocker remains.
- `blocked`: progress cannot safely continue pending external decision/input.
- `failed`: workflow execution failed and no safe continuation is available under current plan.
- `cancelled`: authorized cancellation; preserve completed work and its artifacts.

Transitions require timestamp, actor, reason and source event. Terminal states are not reopened silently; create a new run or explicit reopen event under policy.

## 3. WorkPackage status dimensions

Implementation and verification are independent. Handoff status is separate. Never map `implemented` to `verified`. A `verified` WorkPackage requires the checks defined in its acceptance criteria and supporting ValidationResult/evidence refs. It does not imply QG pass.

## 4. Dependency semantics

- `hard`: consumer cannot start until prerequisite is satisfied.
- `soft`: consumer may begin a bounded preparatory activity, but must reach a synchronization point before relying on the prerequisite.
- `synchronization`: parallel branches must exchange/reconcile specified artifacts before continuation.

Every edge must have a rationale and a referenced contract, artifact, decision, or user constraint. Unknown edges are not guessed. Cycles block affected nodes until owners revise decomposition/contracts.

## 5. Scheduling algorithm

1. Validate node IDs and unique primary owners.
2. Resolve external prerequisites and artifact versions.
3. Detect cycles in hard and synchronization edges; surface soft cycles for owner review.
4. Compute ready nodes whose hard dependencies are satisfied.
5. Partition ready nodes by resource/write-set conflicts and shared decision dependencies.
6. Dispatch safe independent groups; otherwise serialize.
7. Recompute readiness after each state transition or artifact update.
8. Stop on stale baseline, contract incompatibility, permission failure or unresolved material conflict.

The algorithm is a normative planning model; no executable scheduler is included in this package.

## 6. Retry and idempotency

Every retryable step has `max_attempts`, retryable error classes, idempotency key or an explicit `not_retryable` policy, and a baseline recheck requirement. Do not retry external/destructive actions automatically. Reconcile uncertain outcomes with the executor before a retry.

## 7. Completion aggregation

Compute required branch status from WorkPackage and Handoff records. Keep optional branches separate. Workflow completion does not aggregate QG verdicts into a score and does not infer release readiness. The completion report includes independent QG references and their own statuses.
