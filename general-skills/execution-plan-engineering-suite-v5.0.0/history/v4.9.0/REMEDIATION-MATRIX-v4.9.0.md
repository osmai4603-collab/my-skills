# Remediation Matrix — Execution Plan Engineering Suite v5.0.0

**Inputs:** `execution-plan-engineering-v4.6.0(2).zip` and `execution-plan-engineering-v4.8.0(1).zip`.  
**Release status:** `DRAFT / PARTIAL QUALIFICATION`; this matrix records package implementation, not live agent-host sign-off.

| ID | Priority | Finding / requirement | v4.9.0 change | Evidence in package | Status |
|---|---|---|---|---|---|
| UAR-001 | P0 | Two skills lacked one authoritative contract index | Added central registry with current vs legacy versions | `shared/CONTRACT-REGISTRY-v4.9.0.json`; registry tests | IMPLEMENTED & UNIT-TESTED |
| UAR-002 | P0 | v4.6/v4.8 record and contract versions are incompatible | Preserved both format families and explicitly classified v4.6 schemas as legacy; no silent conversion | Registry + migration + legacy contract archive | IMPLEMENTED; MIGRATION QUALIFICATION REQUIRED |
| UAR-003 | P0 | Planning and execution responsibilities need a unified governance boundary | Added role/authority model and cross-skill lifecycle rules | Unified architecture spec; both SKILL.md | IMPLEMENTED; AGENT-HOST BEHAVIOR NOT ASSESSED |
| UAR-004 | P0 | Execution security controls from v4.6 absent from v4.8 core package | Restored path policy, action IDs, protected resources, symlink denial, signed approval/workspace and OS audit validators | `execution-safety/validation/`; security schemas; 14 legacy security tests | IMPLEMENTED & UNIT-TESTED IN LEGACY FORMAT |
| UAR-005 | P0 | v4.8 Execution Record format lacked a supplemental binding to trusted security evidence | Added Security Assurance Record 1.0.0 tied to exact base Execution Record ID+SHA256 | Schema, example, validator, tests | IMPLEMENTED & UNIT-TESTED; HIGH HOST ATTESTATION NOT RUN |
| UAR-006 | P0 | Execution, verification and acceptance roles could be conflated | Added standalone Completion Decision schema/example and mandatory role separation | Completion Decision schema/example; unified architecture spec | IMPLEMENTED AT CONTRACT/DOCUMENT LEVEL; DOWNSTREAM CONSUMER ADOPTION REQUIRED |
| UAR-007 | P0 | End-to-end independent agent-host lifecycle not proven | Defined required host campaign and explicitly kept status NOT_ASSESSED | Independent qualification protocol + release report | OPEN — EXTERNAL EXECUTION REQUIRED |
| UAR-008 | P0 | Local test success must not be confused with release approval | Added release state semantics and explicit non-claims | Release report; bundle validator | IMPLEMENTED & UNIT-TESTED |
| UAR-009 | P1 | Stale evidence must be invalidated after material changes | Retained v4.8 change-impact engine and explicit apply-stale behavior | `lifecycle_control.py`; v4.8 regression suite | IMPLEMENTED & UNIT-TESTED |
| UAR-010 | P1 | Recovery, retries and uncertain side effects require actual-state reconciliation | Preserved recovery protocol and clarified idempotency evidence | Execution Safety SKILL.md; security record design | IMPLEMENTED AS PROCEDURE; REAL INTERRUPTION CAMPAIGN OPEN |
| UAR-011 | P1 | Parallelism needs more than a plan DAG | Preserved planning/runtime gate separation and ownership checks | plan/handoff validators and safety instructions | IMPLEMENTED AT PACKAGE LEVEL; LIVE CONCURRENCY CAMPAIGN OPEN |
| UAR-012 | P1 | Evidence freshness and criterion-level coverage need enforcement | Retained evidence sufficiency/linkage checks and added security outputs digest checking | validators + tests | IMPLEMENTED & UNIT-TESTED |
| UAR-013 | P1 | TCA v4.6 code must not be misapplied to v4.8 record schemas | Marked TCA Intake 1.0–1.2 validator path legacy-only | `SECURITY-ASSURANCE-PROFILE-v4.9.0.md`; README | IMPLEMENTED & DOCUMENTED |
| UAR-014 | P1 | Release needs reproducible package integrity | Regenerate SHA-256 manifest after build | `PACKAGE-CHECKSUMS.sha256` | IMPLEMENTED; independent signature NOT PROVIDED |
| UAR-015 | P2 | Large skill files and duplicate docs | Added shared registry/spec and central source-of-truth references; deeper behavior-preserving modularization deferred | `shared/`; unified spec | PARTIALLY IMPLEMENTED |
| UAR-016 | P1 | Multi-environment compatibility unproven | No compatibility claim; define validation matrix for release campaign | Release report | OPEN — WINDOWS/LINUX/PYTHON/HOST MATRIX REQUIRED |

## Release blockers

1. Independent Planner/Executor/Verifier/Acceptance Owner workflow in actual VS Code and Antigravity hosts.
2. HIGH Assurance run using host-issued signed workspace attestation and real OS filesystem-write audit; do not substitute synthetic fixtures.
3. Downstream consumer migration and acceptance of the standalone Completion Decision 1.0.0.
4. Multi-environment compatibility matrix and independent review/sign-off.
5. Re-run controlled 70-scenario catalog against the exact v4.9.0 package and retain new results; v4.8.0 results remain historical only.
