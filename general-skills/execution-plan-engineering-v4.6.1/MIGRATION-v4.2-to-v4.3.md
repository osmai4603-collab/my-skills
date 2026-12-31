# Migration Guide — v4.2.0 to v4.3.0

## Scope

v4.3.0 primarily changes qualification orchestration, evidence models and release gates. It preserves the TCA three-contract design and v4.2 contract schemas. It is not a plan-manifest or WorkPackage schema migration.

## Package and skill references

- Update the primary skill reference to `execution-plan-engineering@4.3.0`.
- Keep `execution-safety@3.3.0`; update its referenced planning skill to v4.3.0.
- Preserve the original v4.2.0 package and its qualification records as historical evidence. Do not edit old campaign files in place.

## Qualification records

- v4.2 qualification result files are not v4.3 evidence.
- Start a new campaign under `qualification-runs/v4.3.0/`.
- All campaigns must reference the SHA-256 of the same immutable v4.3.0 distribution ZIP.
- Behavioral scenarios increased from 30 to 36. Do not map old scenario PASS rows by index; assess the new catalog by stable scenario IDs.
- Editor campaign evidence must be generated independently for VS Code and Antigravity. Merge using `editor_host_campaign.py merge`; it copies and rehashes evidence.
- Live integration and real project audit templates require a `skill_package_sha256` field matching the same ZIP digest.

## Operating sequence

1. Build the release ZIP and compute its SHA-256.
2. Install exactly that ZIP in the target agent/editor environment.
3. Execute the 36-scenario behavioral campaign.
4. Execute VS Code and Antigravity campaigns separately and merge their evidence.
5. Execute live Execution Safety integration with a real project plan bundle.
6. Conduct an independent real-project TCA audit.
7. Run hosted CI on the exact release commit and retain a success report tied to the ZIP digest.
8. Run release readiness validation and obtain authorized approval.

## Non-destructive migration

- Do not overwrite v4.2.0 artifacts or historical test results.
- Do not promote fake-adapter harness artifacts to qualification evidence.
- Do not mark an unrun editor campaign as PASS based on a terminal-only test.
- Do not reuse campaign evidence after changing the ZIP; rebuild and rerun the affected qualification campaigns against the new digest.
