# Brownfield SOP — API Contract Architect

## Purpose and inputs
Use when changing an existing design or evaluating an existing system. Inputs: approved change request, repository / system baseline, existing owners and contracts, known behavior, applicable profiles, acceptance criteria, and authorization.

## Discovery and baseline
1. Inventory relevant artifacts, decision records, dependencies, versioned contracts, and available implementation / runtime evidence.
2. Record the baseline with source, version, date, and confidence; distinguish observed, inferred, and unknown facts.
3. Identify behavior, ownership, and contracts to preserve; agree an explicit change scope and rollback / recovery conditions.
4. Compare current and target design; trace each proposed change to an approved requirement or decision and assess downstream impact.
5. Update only role-owned design files. Do not modify source code, data, production configuration, endpoints, or another role's contract.

## Quality, recovery, and handoff
Acceptance requires a reproducible baseline, explicit changed / unchanged decisions, compatibility assessment, and evidence for each claim. Preserve the last known-good artifact and record diffs. On conflict or missing owner, stop and mark blocked. Hand off the change proposal and regression evidence; never represent a design delta as deployed or verified.
