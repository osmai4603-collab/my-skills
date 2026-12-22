# Workflow Plan

- **Plan ID / revision:** `<stable ID / revision>`
- **Status:** `draft` / `validated` / `blocked` / `superseded`
- **Scope record:** `<CoordinationScopeRecord@version>`
- **Requested outcome and acceptance:** `<traceable outcome/checks>`
- **Selected specialists/skills:** `<ID@version, owner, required output, selection rationale>`
- **Excluded candidates:** `<material alternatives and reason>`

## Dependency graph
| Node ID | Owner | Required output@version | Required inputs | Acceptance/evidence | Status |
|---|---|---|---|---|---|
| `<node>` | `<one owner>` | `<artifact>` | `<refs>` | `<checks>` | `<planned/blocked>` |

| From | To | Type (`hard`/`soft`/`synchronization`) | Rationale/source ref |
|---|---|---|---|
| `<node/prerequisite>` | `<node>` | `<type>` | `<contract/decision/user constraint>` |

- **Graph validation:** `<cycle/dangling edge/version/freshness result>`
- **External prerequisites and owners:** `<refs or none>`
- **Topological waves:** `<ordered node IDs>`
- **Parallel safety:** `<write-set/resource/decision/version checks>`
- **WIP limits and active capacity:** `<owner-set limit, basis, current load>`

## WorkPackage set
For each independently owned output, record: `work_package_id`; objective; in/out scope; owner; required inputs; expected output and contract/version; dependencies; acceptance/evidence; permitted operations and approvals; risks; recovery owner/constraints; due date only if supplied.

- **Readiness:** `<ready / blocked per node, reason and owner>`
- **Plan provenance:** `<sources, registry versions, actor, timestamps>`
- **Open decisions / blockers:** `<IDs, required owner/action>`
- **P2-07 contract/consumer review:** `<pending or evidence reference>`
