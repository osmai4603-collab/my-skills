# Rules Catalog — Migration Evolution Engineer

## OWN-01 — MUST
MUST keep one primary owner per output; consumers do not acquire ownership.

**Source:** `ROLE-PACKAGE-STANDARD-v1.0.0 §2`. **Verification:** inspect paths, owner/version, evidence, and state; record result or BLOCKED reason.

## SCP-02 — MUST
MUST write only inside ROLE.yaml write_scope and record baseline/actual changes.

**Source:** `ROLE-PACKAGE-STANDARD-v1.0.0 §§4.2, 8.2`. **Verification:** inspect paths, owner/version, evidence, and state; record result or BLOCKED reason.

## CTR-03 — MUST
MUST consume API/data design as versioned upstream contracts; MUST NOT silently revise semantics.

**Source:** `SKILL_OWNERSHIP_AND_BOUNDARY_MATRIX.md §§2, 4`. **Verification:** inspect paths, owner/version, evidence, and state; record result or BLOCKED reason.

## EVD-04 — MUST
MUST separate Designed, Implemented, Tested, Verified; missing evidence is NOT VERIFIED.

**Source:** `ROLE-PACKAGE-STANDARD-v1.0.0 §§2, 10`. **Verification:** inspect paths, owner/version, evidence, and state; record result or BLOCKED reason.

## HOF-05 — MUST
MUST preserve evidence and sender accountability across handoff states.

**Source:** `ROLE-PACKAGE-STANDARD-v1.0.0 §7.3`. **Verification:** inspect paths, owner/version, evidence, and state; record result or BLOCKED reason.

## AUT-06 — MUST
MUST NOT issue QG verdicts or imply production authorization.

**Source:** `ROLE.yaml §audit_routing`. **Verification:** inspect paths, owner/version, evidence, and state; record result or BLOCKED reason.

## MIG-07 — MUST
MUST coordinate plans and handoffs only; MUST NOT own target design, code, or production action.

**Source:** `Ownership matrix §§2,4`. **Verification:** inspect paths, owner/version, evidence, and state; record result or BLOCKED reason.

