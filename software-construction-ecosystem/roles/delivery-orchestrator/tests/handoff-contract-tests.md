# Handoff and Contract Tests

Run these checks against each declared input/output binding and representative handoff record. Schema validity alone does not prove semantic acceptance.

| ID | Test | Expected evidence/result |
|---|---|---|
| HC-01 | Resolve contract ID, version, source, owner, required fields, and consumer for every `consumes.yaml` row | No unknown version is silently substituted; unresolved shared bindings are marked for P2-07 review. |
| HC-02 | Resolve each `produces.yaml` output to one primary owner and all expected consumers | Each coordination output has `delivery-orchestrator` as the sole owner; consumer map is explicit and P2-07 provisional. |
| HC-03 | Validate scope record and profile-resolution evidence | Authority, source/version, status, conflicts, and timestamp are traceable; profile declarations are not presented as resolution. |
| HC-04 | Validate WorkPackage fields and dependency references | Single specialist owner; bounded objective/scope; required inputs; expected output; acceptance evidence; no dangling hard dependency. |
| HC-05 | Validate `requested` then `accepted` Handoff | Receiver response, scope, contract/version, evidence, and acceptance rationale exist; acceptance is not conflated with artifact approval. |
| HC-06 | Validate `rejected` Handoff with a missing field/version | Reason and owner are recorded; original context/evidence remains; corrective action is explicit. |
| HC-07 | Validate `blocked` Handoff due to authority/profile/contract conflict | Affected branch stays blocked; escalation owner and required decision are named; no implicit retry. |
| HC-08 | Validate `completed` Handoff | Receiver's result and evidence are linked; workflow, implementation, verification, and QG statuses remain separate. |
| HC-09 | Remove required evidence or give stale baseline ref | Readiness fails with `blocked`/rejected disposition; stale evidence is not accepted as current. |
| HC-10 | Provide conflicting profiles or shared-write edge | Resolution applies least restrictive authority only when proven compatible; otherwise block/serialize and preserve conflict evidence. |
| HC-11 | Provide compatible and incompatible contract-version changes | Compatible version is accepted only under declared policy; incompatible major/version is rejected or blocked pending owner review. |
| HC-12 | Provide missing or invalid gate report | Referral is preserved; status is `Not Assessed`/`Not Available`; no gate verdict is generated or inferred. |

Record the validator/check version, fixtures, actual output, expected output, and result. A failed test is classified as package defect, missing information, or out-of-scope change and is routed to the relevant owner.
