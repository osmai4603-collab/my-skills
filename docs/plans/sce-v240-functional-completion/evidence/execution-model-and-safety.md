# Execution Model and Safety Constraints

- Product operating model stays Editor-Native. No independent runtime, background dispatcher or worker pool is in scope.
- The current v2.4.0 archive remains read-only; all future work (after authorization) must use a separately identified working copy.
- Each editor/agent host is qualified independently. Record editor, extension, agent/model, session identity, tools and exact skill version.
- A native or otherwise host-supported skill invocation must be evidenced; opening a skill file or providing a generic instruction is not sufficient by itself for L2.
- If a host capability is unavailable, record `tool_unavailable` / `BLOCKED`; do not simulate a PASS.
- Single-task waves are the default. Execution-safety must inspect file ownership, Git state, dependencies, contracts, data, configuration, shared resources and integration before any concurrency.
- Use non-production fixtures and isolated workspaces. Production deployment, destructive migrations and data mutation are excluded.
