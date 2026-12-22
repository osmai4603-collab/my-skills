# Greenfield SOP

## Purpose and applicability
Use when coordinating a new system, project, or subsystem without assuming an existing product baseline. This procedure adapts the approved role-package Greenfield method template. It does not create specialist requirements or technical design artifacts.

## Inputs
- Human-authorized outcome, requester authority, exclusions, and constraints: `<references>`
- Product/project context and approved brief, if available: `<artifact-id@version>`
- Candidate specialist registry and ownership matrix: `<versioned references>`
- Applicable profile IDs/versions and approval policy: `<references>`
- Proposed consumers, expected specialist outputs, and acceptance evidence: `<references>`

## Procedure
1. Confirm that the request is authorized and classify the mode as Greenfield; if evidence shows an existing system, stop and resolve the mode before planning.
2. Record the goal, in-scope/out-of-scope work, protected areas, assumptions, decisions, approval boundaries, stop conditions, and requester-supplied constraints.
3. Resolve profiles without treating a draft or unassessed declaration as supported capability. Preserve unresolved items and use the most restrictive compatible constraints.
4. Inventory candidate specialist owners and their contract versions. Identify output owners before creating WorkPackages; do not create or fill a specialist artifact.
5. Build a dependency DAG from declared input/output and decision prerequisites. Validate unique ownership, hard prerequisites, cycles, resource conflicts, and safe WIP before sequencing.
6. Create one bounded WorkPackage per independently owned output. Include objective, scope, inputs, owner, expected output, acceptance checks, evidence, permissions, approvals, dependencies, and recovery constraints.
7. Dispatch only through the trusted, available registry and only after readiness/authority checks; require an explicit receiver response.

## Quality and acceptance checks
- Scope, authority, profiles, assumptions, and owners are recorded and traceable.
- Each required output has exactly one specialist primary owner and a contract/version reference.
- The graph is acyclic; hard dependencies are resolvable; parallel work has explicit resource/write-set safety evidence.
- The plan distinguishes implementation, verification, handoff, workflow-run, and QG states.
- No fabricated approval, specialist output, verification claim, or QG verdict appears.

## Completion, recovery, and handoff
- Completion criteria: `<plan acceptance checks and evidence references>`
- On planning failure, preserve the draft graph and rationale; revise only after the responsible owner resolves the issue.
- Use `../contracts/handoffs.md` for every transfer; record `requested`, `accepted`, `rejected`, `blocked`, or `completed` explicitly.
- Stop and escalate missing authority, ownership, contracts, material ambiguity, cycle, profile conflict, or unsafe concurrency.
