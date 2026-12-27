# P4-02 Invocation Design Evidence

| Acceptance criterion | Result | Evidence |
|---|---|---|
| AC-063 | PASS | The VS Code Copilot SDK skill mechanism is identified and an explicit `BLOCKED` fallback is defined for Antigravity when no auditable native invocation exists |
| AC-064 | PASS | The design contains no dispatch service, runtime, worker pool, or simulated invocation |
| AC-065 | PASS | The decision record requires session, host, agent/model, skill identity, invocation, application, verification, and raw evidence fields |
| AC-066 | PASS | The design is limited to isolated test workspaces and excludes production deployment and background multi-agent execution |

## Host decision

- VS Code 1.144.0: Editor-native skill dispatch is available through the registered Copilot SDK skill mechanism.
- Antigravity: SNAP 2.43.1 / revision 102; after repairing `SKILL.md` YAML frontmatter (`description: >-`) and registering `.agents/skills/execution-plan-engineering/`, fresh-session `<skills>` discovery, `read_file` loading, and validator execution are now `PASS` in conversation `51cc6e6a-8083-4b15-99b8-0b4ba29b7b48`. Raw proof is in [P4-02-antigravity-fresh-session-proof.md](./P4-02-antigravity-fresh-session-proof.md) (prior blocked runs are preserved in [P4-02-antigravity-rerun.md](./P4-02-antigravity-rerun.md) and [P4-02-antigravity-native-loader-rerun.md](./P4-02-antigravity-native-loader-rerun.md)).

The task is complete as a design and blocked-path decision. This is not a claim that the full cross-host L2 invocation campaign passed.
