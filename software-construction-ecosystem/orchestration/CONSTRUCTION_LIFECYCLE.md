# Construction Lifecycle & Handoffs

**Document ID:** `SCE-FLOW-001` · **Version:** `0.1.0` · **Status:** Proposed

## 1. Workflow overview

```mermaid
flowchart TD
  A[Project Context & Discovery] --> B[Requirements Baseline]
  B --> C{QG-1 Functional Gate}
  C -->|Pass or approved conditional| D[Domain Model & UX]
  C -->|Fail / Blocked| B
  D --> E[Solution Architecture]
  E --> F{QG-2 Architectural Gate}
  F -->|Pass or approved conditional| G[Data / API / Detailed Design]
  F -->|Fail / Blocked| E
  G --> H[Backend / Frontend Construction]
  H --> I[System Integration & Quality Engineering]
  I --> J[Continuous QG-3 + QG-6]
  J --> K[Platform Delivery & Deployment Readiness]
  K --> L[QG-4 + QG-5 + QG-6 Release Checks]
  L --> M[Release / Operate / Improve]
  M --> N[QG-7 periodic review]
  N --> B
```

The diagram is a default dependency flow, not a rigid waterfall. UX, data and API design may run in parallel where dependencies and ownership are explicit. Security engineering starts at discovery/design and remains continuous.

## 2. Work package lifecycle

`proposed → ready → in_progress → implemented → validating → verified`

Alternative terminal or non-terminal states:

- `partially_implemented`
- `blocked`
- `rejected`
- `cancelled`
- `not_applicable`

Transitions must record the actor/skill, timestamp, reason, and relevant artifact references. `verified` requires the planned validation checks to pass; it is not equivalent to an independent QG verdict.

## 3. Handoff requirements

Every handoff must include:

- sender and receiving skill IDs;
- work package and project context references;
- input artifact IDs and versions;
- expected outputs and acceptance criteria;
- dependencies and known constraints;
- unresolved questions, risks, and blocked items;
- contract versions.

The receiving skill must be able to accept, reject, or mark the handoff blocked with a reason. It must not silently reinterpret upstream decisions.

## 4. Gate checkpoints

### QG-1 before implementation

The requirements-producing skills provide requirements, acceptance criteria, and edge cases. `level-1-functional-gate` alone issues the QG-1 verdict. The software-levels README says code should not begin if the specified critical FN MUST criteria are not PASS.

### QG-2 before structural implementation

The architecture skill provides architecture views, ADRs, quality attribute scenarios, and boundaries. `level-2-architectural-gate` owns QG-2. Threat model `SC-05` is routed to QG-6 according to the shared boundary contract.

### QG-3 and QG-6 continuously

Code construction, tests, and CI provide inputs to QG-3; security tooling and control evidence feed QG-6. Security findings are not double-counted as engineering findings.

### QG-4 / QG-5 / QG-6 before release

Packaging, pipeline and IaC evidence feed QG-4; telemetry, SLOs, alerting and rollback evidence feed QG-5; security evidence remains owned by QG-6.

### QG-7 periodic

Delivery and DevEx instrumentation produce data. QG-7 owns productivity-governance findings and the use of those metrics.

## 5. Brownfield workflow

For an existing project, discovery must establish:

1. repository structure and existing architectural guidance;
2. current working-tree changes and protected assets;
3. current build/test commands and baseline results where feasible;
4. existing requirements, contracts, ADRs and migration history;
5. scope of allowed files and resources;
6. compatibility constraints and rollback/recovery options.

A baseline failure that predates the task must be recorded separately from a regression introduced by the Change Set.

## 6. Stop conditions

A skill must pause and return `Blocked` or request an explicit approval when:

- a required decision belongs to the user/product owner and no authorized decision exists;
- the requested change exceeds the defined scope;
- destructive or irreversible work is required but not authorized;
- the required input contract is missing or contradictory;
- the current project state cannot be safely distinguished from the intended change;
- validation failure indicates a material regression and no safe remediation path is defined.

## 7. Editor-native execution (v2.4.0)

يقرأ الوكيل المضيف تعريف المهارة ومراجعها داخل محرر الأكواد وينفذ فقط الأدوات المتاحة والمصرح بها. تحفظ الخطة والتقدم والأدلة في مساحة العمل باستخدام `EditorWorkflowLedger@1.0.0`. لا يوجد Runtime مستقل أو dispatch خلفي. التنفيذ المتسلسل هو الافتراضي، وأي وظيفة غير متاحة تسجل بوضوح ولا يُدعى نجاحها.
