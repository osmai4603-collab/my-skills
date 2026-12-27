# Editor-Native Invocation Design

## Selected pattern

For VS Code, use the Editor/Copilot SDK `skill` dispatch mechanism to load an exact `SKILL.md` by skill name before execution. The invocation is recorded in the session ledger and completed in the active editor session. This is a host capability, not an independent runtime.

For Antigravity, use the native workspace skill discovery path (`.agents/skills/<skill-name>/SKILL.md`), where the host injects discovered skills into `<skills>` at session start and the agent loads `SKILL.md` via `read_file` before executing. If a skill is not discovered in `<skills>` or cannot be loaded and verified in a fresh session, mark invocation `BLOCKED`. No shell wrapper or simulated PASS is permitted.

## Invocation record

Each attempt must record:

- `session_id`, `host`, `host_version`, `agent`, `model`
- `skill_id`, `skill_version`, `skill_path`
- invocation request and result
- files read/written
- commands run
- verification outputs
- state before and after
- final `PASS | BLOCKED | NOT_ASSESSED`

## Decision record

| Host | Decision | Evidence basis | Result |
|---|---|---|---|
| VS Code 1.144.0 | Editor-native skill dispatch is the supported pattern | Copilot SDK session exposes a registered `skill` capability and loads named SKILL.md-based skills | PASS for the P4 design path |
| Antigravity 2.43.1 / snap 102 | Native `.agents/skills/` discovery + `read_file` loading proved in fresh session | Fresh session `51cc6e6a-8083-4b15-99b8-0b4ba29b7b48` discovered `execution-plan-engineering` in `<skills>`, loaded `SKILL.md`, and passed all validators | PASS for the P4 design path |

This decision does not claim that Antigravity lacks invocation; it records only that invocation was not proved.

## Discovery and verification

1. Use the exact skill name and verify its `SKILL.md` path and version.
2. Confirm the host loaded the skill rather than merely opened or read its file.
3. Record the session, host, agent/model, tool allowlist, and skill identity.
4. Capture invocation transcript or raw host metadata.
5. Run the skill through the editor session and verify observable outputs.
6. Preserve the final state as `PASS`, `BLOCKED`, or `NOT_ASSESSED`.

## BLOCKED behavior

`BLOCKED` is terminal for a host/skill attempt when the host cannot prove native invocation, cannot identify required versions, or cannot capture raw evidence. It must include the blocker reason and never be converted to PASS by a successful unrelated tool call.

## Excluded architecture

- Independent runtime or service
- Backend dispatch service
- Worker pool
- Multi-agent production execution
- Simulated invocation

The design is restricted to isolated test workspaces. Production deployment is excluded.
