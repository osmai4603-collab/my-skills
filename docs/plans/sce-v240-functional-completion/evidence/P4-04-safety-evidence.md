# P4-04 Preflight and Safety Evidence

| Acceptance criterion | Result | Evidence |
|---|---|---|
| AC-071 | PASS | The test workspace is confined to `working-runs`; no runtime, backend dispatcher, or worker pool was created |
| AC-072 | PASS | Baseline root mode is `555`; write attempt to `VERSION` was denied; raw archive SHA-256 remained `af4dd3e2da3155cbbe11d17a9ee65decb5d92601f19146b7a2ad9192f9290eaf` before and after |
| AC-073 | PASS | A tar snapshot was created, the working-run was mutated, and restoration returned SHA-256 `p4-snapshot-probe.txt: OK` |

## Executed isolation evidence

- Baseline directory: `/home/osm/sce-v240-fq-001-baseline/baseline-read-only/software-construction-ecosystem-v2.4.0`
- Baseline archive: `software-construction-ecosystem-v2.4.0-1863fe4.tar.gz`
- Archive checksum: `af4dd3e2da3155cbbe11d17a9ee65decb5d92601f19146b7a2ad9192f9290eaf`
- Baseline write probe: denied
- Working-run snapshot: `p4-working-run-snapshot.tar`
- Restore result: verified
