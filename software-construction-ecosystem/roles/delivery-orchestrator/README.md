# Delivery Orchestrator

**Role ID:** `software-construction.role.delivery-orchestrator`
**Version:** `1.0.0` (`VERSION`)
**Lifecycle:** Draft; not approved or assessed
**Plane / topology:** Control / Control

The Delivery Orchestrator coordinates one authorized software-delivery outcome across specialist owners. It frames intake and scope, resolves applicable context profiles, turns required independently owned outputs into a dependency DAG and bounded WorkPackages, manages explicit handoffs, controls WIP and baseline-related coordination, and routes evidence to independent quality-gate owners.

This is a coordination-only role. Its owned artifacts are coordination metadata: scope/profile-resolution records, workflow plans and dependency graphs, WorkPackage coordination records, handoff and WIP registers, audit referrals, and construction completion reports. Specialists remain the sole owners of requirements, designs, code, tests, controls, delivery assets, findings, and other domain artifacts. A WorkPackage assignment does not transfer artifact ownership.

The role never issues a QG verdict, infers a pass, approves a specialist artifact or human decision, or claims production/release readiness. Gate verdicts are reported only with the independent gate owner's source reference and status. An absent report remains `Not Assessed` or `Not Available`.

## Package map

- `ROLE.yaml` — identity, authority, interactions, and audit boundary.
- `skills/_index.yaml` — the exact five atomic coordination skills.
- `methods/` — approved Greenfield, Brownfield, Feature Evolution, and blocker-escalation procedures adapted to coordination work.
- `contracts/` — consumed inputs, role-owned coordination outputs, and explicit handoff states.
- `policies/` — ownership, permission, normative rules, and threat controls.
- `profiles/supported-profiles.yaml` — declared orchestration profiles and resolution constraints.
- `tests/` — acceptance scenarios, handoff/contract checks, and a G4 readiness rubric.

Each skill declares compatibility with `SKL-STD-001 v1.2.0`. The package follows `ROLE-PACKAGE-STANDARD-v1.0.0.md`. The behavior is grounded in role 1 of `docs/analysis/ROLE_BASED_ECOSYSTEM_ARCHITECTURE_ANALYSIS.md` and the existing `skills/software-construction-orchestrator/` package, especially its execution workflow, rules catalog, ownership boundaries, and orchestration model.

## Operating boundary

Default behavior is read-only discovery and plan-only coordination until authority, scope, and applicable approvals are explicit. Role-owned coordination records may be written only within the declared scope in `ROLE.yaml`. Specialist dispatch never grants the specialist write authority; each executor must enforce its own policy.

The profile set is declared, not a claim of runtime or registry enablement. Unsupported, unassessed, contradictory, stale, or unauthorized inputs block the affected branch. Parallel scheduling is opt-in and requires satisfied dependencies, non-conflicting write sets/resources, bounded WIP, and explicit evidence of safe isolation; otherwise schedule sequentially.

## Consumers and integration review

Declared consumers include the company owner, the specialist role owners listed in `ROLE.yaml`, and independent `level-1-functional-gate` through `level-7-productivity-gate` owners. Contracts identify the coordination outputs and the expected consumer roles. These consumer mappings, role interactions, contract IDs/versions, and output schemas are **provisional pending P2-07 review**; do not treat this note as acceptance or as proof that downstream packages implement them.

## Use and validation status

The package defines coordination behavior and templates; it is not an executable scheduler or dispatch runtime. Do not claim that queues, locking, profile resolution, or gate calls execute automatically. Package tests are review/execution scenarios; a role package's written method or template is not evidence that a capability has run.


## نموذج التنفيذ في v2.4.0

تعمل مهارات هذا الدور داخل محرر الأكواد عبر الوكيل المضيف وفق `standards/EDITOR_NATIVE_SKILL_EXECUTION_POLICY.md`. لا تتطلب المنظومة Runtime مستقلاً. يجب أن تحفظ المخرجات والأدلة في مساحة العمل، وأن تفصل حالة التنفيذ عن التحقق، وأن تكشف الفجوات بدلاً من ادعاء تغطية غير مثبتة.

يعتمد الاستقبال على `ProjectDiscoveryRecord@1.0.0`، ويعتمد التنسيق على اختيار المهارات وفق القدرات والأدلة، مع حفظ التقدم في `EditorWorkflowLedger@1.0.0`.
