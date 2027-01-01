# v4.9.0 Independent Qualification Plan

**Current status:** `NOT_ASSESSED` for agent-host qualification.

## Required roles

Use distinct Planner, Executor, Verifier and Acceptance Owner identities for high/critical cases. Preserve agent principal/session IDs, host details and authorization source. Do not let a skill mark its own simulated output as independent evidence.

## Required lifecycle campaign

1. Create a plan from a controlled request and repository baseline.
2. Validate source coverage, requirement traceability, WorkPackage and three-contract consistency.
3. Review and approve the plan baseline.
4. Generate and validate handoff against exact plan and contract revisions.
5. Run preflight; include modified/untracked user files and path/symlink test cases.
6. Execute approved tasks and produce Execution Record + Security Assurance Record.
7. Test positive and negative approval, path, protected-resource, output-hash and stale record cases.
8. Independently verify all acceptance criteria and evidence sufficiency.
9. Issue/reject/defer standalone Completion Decision as appropriate.
10. Exercise interruption, retry, rework authorization, stale evidence, partial completion and closure blocking.
11. Re-run the retained 70 scenarios against exact v4.9 package digest and record each result artifact.
12. Run on actual supported VS Code and Antigravity hosts; collect prompt, agent identity, tool trace, commands, outputs, Git diff, report and reviewer decision.

## Release blockers

No release approval until required scenarios have been run, failures triaged, required gates pass, a separate reviewer signs the result, and an authorized approver grants release approval. Package-local tests do not close these gates.
