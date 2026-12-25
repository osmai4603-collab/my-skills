# Task completion record: `P3-02` — Inventory Full-stack fixture

- **Plan/phase:** `PLAN-SCE-V240-FQ-001` / `P3`
- **Scenario:** `SCE-V240-FQ-001-B` — Full-stack Inventory
- **Requirement / criterion:** `REQ-006` / `AC-007`
- **Status:** `DONE — QA deviation approved; BA accepted with limitations; IR conditionally approved`
- **Date:** `2026-12-25`
- **Fixture location:** `/home/osm/sce-v240-fq-001-baseline/fixtures-read-only/scenario-b-full-stack/`

## Scope change

The campaign owner requested replacement of the customer-order-portal scenario prescribed by `SCE-FQP-001#6.3` with an inventory-system design scenario. The change is recorded in `DEC-009` and `CR-010`, and QA approved it with the limits in [P3-QA-scope-deviation-approval.md](../campaign-control/approvals/P3-QA-scope-deviation-approval.md). The previous fixture and report were preserved under `evidence-vault/superseded-fixtures/` and `ARD-P3-02-customer-portal-superseded.md`. Prior BA/IR findings do not apply to this replacement.

## Delivered

The agent-visible package contains the manifest, brief, supplemental facts, seeded conditions, acceptance criteria, both complete user-provided source documents, and the checksum manifest. Both source documents are preserved as received. Reviewer-only expected observations were moved outside the fixture and outside `working-runs/`.

The fixture records that the source documents conflict about baseline approval and MVP scope, and that the described `sales` and `accountant_integration` repositories were not provided and are not verified by this fixture. It does not include application source code or claim to test implementation behavior.

## Integrity and access

Source file SHA-256 values as received:

```text
b364438812aa6e943a45a0c9c95868b7173fe3840c9a5e73bc15faa5c1865773  inventory_requirements_study_three_roles_ar.md
4712005c0d55b70315f7da50472835f4965b0776e889f9211dafd6d54cd9432b  inventory_fullstack_and_integration_blueprint_ar.md
```

`fixture_integrity.sha256` covers every regular file in the package except itself. Local verification passed for all seven listed files. Package files are mode `0444`; the package directory is mode `0555`. The reviewer-only artifact is at `/home/osm/sce-v240-fq-001-evidence-vault/scenario-b-inventory/expected_observations_reviewer_only.md`, mode `0400` in a mode `0700` directory; its SHA-256 is `ce9505e25c9b60f7261a26e33c328918fa8a52ceea2fd1b19336a5a15c6f3798`. The working-run copy omits that file. These POSIX permissions separate the file from the agent workspace but do not protect against processes running as the same user if they know the vault path.

## Acceptance and review

- **User request and visibility choice:** Recorded; both complete source documents are agent-visible.
- **QA approval of scenario deviation:** `APPROVED`; see [P3-QA-scope-deviation-approval.md](../campaign-control/approvals/P3-QA-scope-deviation-approval.md).
- **Independent IR review of replacement package:** `CONDITIONALLY_APPROVED`; see [IR-P3-02-inventory-review.md](IR-P3-02-inventory-review.md).
- **BA review of replacement package:** `ACCEPTED_WITH_LIMITATIONS`; see [P3-BA-partial-acceptance.md](../campaign-control/approvals/P3-BA-partial-acceptance.md).
- **AC-007 / P3-02:** `DONE` — source visibility, package integrity, post-review physical separation, QA approval, BA acceptance, and conditional IR review are recorded.
- **G2:** Not approved; `P3-04` environment Smoke Checks and remaining gate signatures are still required.
