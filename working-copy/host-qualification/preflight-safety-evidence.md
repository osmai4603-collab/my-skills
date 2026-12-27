# P4-04 Preflight and Safety Evidence

## Sandbox layout

- `sandbox-layout/baseline-snapshot/`: immutable baseline snapshot location
- `sandbox-layout/working-runs/`: agent write/read workspace
- `sandbox-layout/evidence/`: raw preflight and test evidence

## Editor-Native boundary

All P4/P6 work is executed in the editor session and the working copy. No independent runtime, backend dispatch, or worker pool is created.

## Baseline protection

The baseline is available at `/home/osm/sce-v240-fq-001-baseline/baseline-read-only/software-construction-ecosystem-v2.4.0` and is root mode `555`.

- Raw baseline archive: `software-construction-ecosystem-v2.4.0-1863fe4.tar.gz`
- Archive SHA-256: `af4dd3e2da3155cbbe11d17a9ee65decb5d92601f19146b7a2ad9192f9290eaf`
- Archive SHA before write probe: same hash
- Archive SHA after write probe: same hash
- Write attempt to `VERSION`: `BASELINE_WRITE_DENIED`

## Read/write probe

Create a uniquely named working-run file, read it, modify it, and delete it only if cleanup is explicitly allowed. This probe must leave baseline Git state unchanged.

Executed evidence:

- Probe SHA-256: `976b62e68219a5b70cca9f6f991312d52a8f5e13be65552c5bc02d6c5ed000d4`
- Read completed successfully.
- Copy write completed successfully in `sandbox-layout/evidence/p4-read-write-probe-copy.txt`.
- Git HEAD at probe time: `d65ad797b23146253aa4debe798b98fbb48b1dbb`.
- Git status remained scoped to `?? working-copy/host-qualification/`.
- Tar snapshot created at `sandbox-layout/baseline-snapshot/p4-working-run-snapshot.tar`.
- Mutated working-run hash: `sandbox-layout/evidence/p4-snapshot-mutated.sha256`.
- Snapshot restore hash check: `p4-snapshot-probe.txt: OK`.
- Final result: `TAR_SNAPSHOT_RESTORE=VERIFIED`.

## Snapshot requirement

Before each L2 run:

1. Record Git commit and status.
2. Capture SHA-256 of mutable working-run inputs.
3. Save filesystem snapshot or tar manifest.
4. Execute the run.
5. Capture post-run status and diff.
6. Restore or isolate mutable files before retry.
