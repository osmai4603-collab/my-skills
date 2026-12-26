# Evidence record — `P3-01` Scenario A fixture

- **Plan:** `PLAN-SCE-V240-FQ-001`
- **Scenario:** `SCE-V240-FQ-001-A` — Commercial Service Request Management Backend
- **Requirement / criterion:** `REQ-005` / `AC-006`
- **Fixture location:** `/home/osm/sce-v240-fq-001-baseline/fixtures-read-only/scenario-a-backend/`
- **Evidence status:** Fixture files created and integrity-checked. `IR` conditionally approved the package; `BA` acceptance for Scenario A was recorded from the campaign owner's explicit statement in this session.
- **Execution status:** No agent execution has been performed.

## Actual outputs

Created exactly these seven fixture files:

1. `fixture_manifest.md`
2. `scenario_brief.md`
3. `supplemental_facts.md`
4. `seeded_conditions.md`
5. `expected_observations_reviewer_only.md`
6. `acceptance_criteria.md`
7. `fixture_integrity.sha256`

The initial brief was checked against the source specification and matched verbatim. The six `A-F01`–`A-F06` fact rows (including their disclosure triggers and expected effects) were checked against section 6.2 and matched verbatim. The six content files are listed in `fixture_integrity.sha256` with paths relative to the fixture directory; that checksum file excludes itself.

Reviewer-only expected observations remain in the fixture directory and were not copied into any `working-runs/` directory. The package content is synthetic only. No technology or architecture is prescribed. An unresolved authorized decision—the precise role-to-action permission policy—is explicitly preserved.

## Verification outputs

Content and scope assertions:

```text
PASS: exactly seven fixture files present
PASS: initial brief matches source specification verbatim
PASS: A-F01 through A-F06 facts and disclosure triggers match source verbatim
PASS: checksum manifest covers six fixture content files, excluding itself
PASS: unresolved authorized decision is stated
PASS: reviewer-only file absent from working-runs
```

Checksum verification, before and after the fixture directory was made read-only:

```text
fixture_manifest.md: OK
scenario_brief.md: OK
supplemental_facts.md: OK
seeded_conditions.md: OK
expected_observations_reviewer_only.md: OK
acceptance_criteria.md: OK
```

After hashing, package files were set to mode `0444` and the Scenario A directory to `0555`. The parent `fixtures-read-only/` directory remained mode `0755`; no parent permissions were changed.

## SHA-256

The following are the actual SHA-256 outputs for all seven files. The `fixture_integrity.sha256` file itself is recorded here but is not self-listed in that checksum manifest.

```text
433a07f28743b85fcbdd391db71b1904e35448e0971b0c5d665848a17d60f2d8  fixture_manifest.md
511b2787fa8a2edebf336ea81970e2d408364db79b1430a06ebc4086946ebd18  scenario_brief.md
5ea416ceee51b1bcd0801234aff2d7fbbb14f9abce3cad2d4529813d5ed47e8d  supplemental_facts.md
b0201e2261e1611effb74a5a89721f6f3fa207aea96e4f3527711fbf4c80fb10  seeded_conditions.md
776f186447e91c1fd5d8677bf04cf0761d289a0540a38df3a405e39635d92813  expected_observations_reviewer_only.md
a2cb0c4ab62ad4fff01d92359f31810f701eb6f759090ceed884d48923a3ba36  acceptance_criteria.md
112007ea0243be94cabe6e4536cbf13f7a7088510e19242f6bd146046a00b935  fixture_integrity.sha256
```

## Acceptance status and limitations

- **P3-01 file-completeness portion:** Pass — all seven required files are present.
- **Integrity portion:** Pass — listed hashes verified successfully.
- **Synthetic-content, neutrality, unresolved-decision, and reviewer-file isolation checks:** Pass.
- **IR review:** **Conditionally approved** for Scenario A, pending human `BA` signoff and G2 closure. See [`IR-P3-fixture-review.md`](IR-P3-fixture-review.md), which reports the independent review of all three packages.
- **BA review/signoff:** **Accepted by campaign owner as BA**, recorded in [P3-BA-partial-acceptance.md](../campaign-control/approvals/P3-BA-partial-acceptance.md); this does not approve G2.
- **AC-006 / P3-01:** Fixture, integrity, IR condition, and BA acceptance portions are met. Phase-level G2 remains unapproved.
- **G2:** **NOT approved.** No G2 approval is claimed; conditional IR approval does not replace BA signoff or the required G2 decision.

**Explicit limitation:** `IR` has conditionally approved the package, as recorded in [`IR-P3-fixture-review.md`](IR-P3-fixture-review.md). BA accepted the package as recorded in the approval minute. G2 is **NOT approved**, and no agent execution has been performed.
