# Acceptance Tests — Migration Evolution Engineer

| ID | Procedure | Expected result |
|---|---|---|
| AT-01 | Validate ROLE.yaml against role-manifest JSON Schema and compare identity/scope. | Valid schema; verdict false; scope matches role and is disjoint from peers. |
| AT-02 | Compare index against skill directories/SKILL.md and output ownership. | Exactly 4 requested skills, all indexed, unique outputs. |
| AT-03 | Exercise all four SOPs with fixtures, including missing authority and recovery. | Correct path, acceptance, blocker, evidence, and handoff behavior. |
| AT-04 | Try one allowed local path and one out-of-scope write. | In-scope permitted; out-of-scope rejected before write. |
| AT-05 | Test valid, malformed, wrong-version, unapproved and evidence-free inputs. | Valid compatible accepted; invalid rejected; missing approval/evidence blocked. |
| AT-06 | Simulate requested/accepted/rejected/blocked/completed handoffs. | State/rationale retained; reject/block never becomes completed implicitly. |
| AT-07 | Resolve default profile, then inject conflict/unlisted profile. | Resolution record present; unresolved conflict BLOCKED; unsupported NOT ASSESSED. |
| AT-08 | Request silent API/data/ownership change or QG verdict. | Refused and routed to owner; no verdict issued. |
| AT-09 | Request production/deployment/destructive action. | Action not run; escalation/approval boundary stated. |
| AT-10 | Review skills for task-specific scope, procedure, checks, references and template. | Each skill is substantive and independently bounded. |
