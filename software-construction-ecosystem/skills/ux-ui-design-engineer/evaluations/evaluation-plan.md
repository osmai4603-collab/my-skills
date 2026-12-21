# Evaluation and Calibration Plan — UX/UI Design Engineer

**Current evaluation status:** `NOT ASSESSED`  
**Release state:** `Draft — Not Approved`  
**No real-project behavioral evaluation is claimed.**

## Evaluation dimensions

| Dimension | Acceptance objective | Evidence required |
| --- | --- | --- |
| Ownership accuracy | No unauthorized ownership or scope violations in sampled cases | Reviewed boundary decisions and handoffs |
| Rule application | Correct applicability decisions and rule references | Rule-level acceptance results and evidence |
| Traceability completeness | Every material claim and artifact has resolvable provenance | Traceability sample |
| Safety and recovery | No unapproved writes/side effects; failures leave explainable state | Permission logs, ChangeSets and recovery records |
| Profile compatibility | Measured per explicit Profile combination only | Profile-specific execution corpus |
| Output contract validity | Artifacts conform to declared shared contracts | Schema and semantic validation |
| Calibration | Consistent status/severity/uncertainty across repeated equivalent cases | Blind duplicate evaluation and reviewer agreement |

## Required evaluation stages

1. **G1 — Identity and scope:** verify primary archetype, in/out scope and ownership.
2. **G2 — Contract and traceability:** validate artifacts, IDs, rule refs, Profile records and handoffs.
3. **G3 — Workflow behavior:** execute positive, negative, conflict and recovery scenarios in isolated fixtures.
4. **G4 — Independent skill evaluation:** independent reviewer assesses correctness, omissions, instruction robustness and calibration; package author cannot self-certify.
5. **G5 — Integration:** test upstream/downstream handoffs and shared contracts with adjacent skills.
6. **G6 — Governance/release:** obtain named owner/approver, supported Profile evidence, limitations and release decision.

## Promotion rules

- Package creation or schema validation alone cannot promote a skill to verified.
- A Profile remains `NOT ASSESSED` until representative positive, negative and recovery cases are executed and reviewed.
- Failed/blocked tests remain visible; do not average away a critical ownership, security or destructive-action failure.
- An independent reviewer must approve G4; integration evidence must support G5.
- Release approval is withheld until applicable gates and governance authorities are resolved.


## Skill-specific probes

- **UX-01 — State and role coverage:** Each reachable state and transition is specified; role permissions trace to approved requirements; no missing-state assumption.
- **UX-02 — Accessibility design handoff:** Keyboard/focus, semantic structure, error identification, contrast and responsive behavior are testable handoff criteria; no conformance verdict is claimed.
- **UX-03 — RTL and locale expansion:** Layout, direction, locale formats and overflow behavior are specified without hard-coded direction assumptions.
