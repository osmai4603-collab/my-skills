# Host Capability Matrix

| Host | Exact version | Agent/model | Skill invocation | Tools | Evidence state |
|---|---|---|---|---|---|
| VS Code | 1.144.0, commit `2c33b50b16c472efe58357d1d2a8a5414bc23fbf`, x64 | Copilot SDK in VS Code; model = UNKNOWN in this environment | Tool-backed `skill` invocation available for registered SKILL.md skills | Bash, file view/edit/search, session tools; exact tool allowlist = session-specific UNKNOWN unless captured per run | PARTIAL: invocation mechanism identified, full L2 run remains P6 |
| Antigravity | Snap revision 102, package 2.43.1 | Gemini Hydrogen (Medium) (session-captured) | Native `.agents/skills/` discovery (`<skills>` prompt injection + `read_file` instruction loading) proved in fresh session `51cc6e6a-8083-4b15-99b8-0b4ba29b7b48` | File read/write/edit, shell (`run_command`), search, subagents; exact per-run tool allowlist captured per session | PARTIAL: native discovery and execution proved; full L2 run remains P6 |

## Environment capture

- Host OS: Linux `7.2.6-76070206-generic`, x86_64
- Git: 2.43.0
- Copilot SDK session ID: UNKNOWN (no environment variable exposed)
- Skill root: `/home/osm/my-skills`
- SKILL.md files found: 120
- VS Code extension inventory: captured in P4-01 execution evidence
- P4-01 does not claim runtime qualification and does not introduce an independent runtime.

## Hard constraints

- Editor-Native only.
- No backend dispatch service, worker pool, or independent runtime.
- Unknown capabilities remain `UNKNOWN` or `BLOCKED`; they are never inferred as PASS.
