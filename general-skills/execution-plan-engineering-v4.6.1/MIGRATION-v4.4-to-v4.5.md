# Migration: Execution Plan Engineering 4.4.0 → 4.5.0

## Compatibility

- The TCA three-contract model is unchanged. WorkPackage, Execution and Verification Contracts retain their existing schema versions.
- EPE 4.5.0 emits TCA Execution Intake `1.1.0`. Execution Safety 3.4.0 reads both `1.0.0` and `1.1.0`.
- The previous `1.0.0` schema is preserved as `execution-safety/contracts/tca-execution-intake-v1.0.schema.json`. Do not rewrite archived historical intakes.
- Execution Record schema remains `1.1.0`; `approval_refs` is optional for backward compatibility. New records should include it whenever an approval-gated action or scope expansion is recorded.

## Required migration steps

1. Replace the paired EPE/Execution Safety package with EPE 4.5.0 and Execution Safety 3.4.0 as a matched pair.
2. Regenerate new TCA Intakes from approved contracts; do not edit older frozen intakes in place.
3. Confirm the `1.1.0` projection includes dependency, environment, tool, strategy, resource and approval controls.
4. For each performed approval-gated action, add the corresponding frozen `approval_ref` to the Execution Record `approval_refs` array.
5. For explicit write-scope approval, record the scope-expansion approval reference in both `handoff_package.scope_expansion_approval_ref` and `approval_refs`.
6. Run the EPE contract validators and Execution Safety TCA/Execution Record validators before using the live execution gate.
7. Keep old v4.4 evidence under its original version. The v4.4 behavioral results and signatures must not be relabelled as v4.5 evidence.

## Qualification boundary

The 20 cross-skill contract tests are not a substitute for the 36 live behavioral scenarios or actual Execution Safety agent execution. New qualification must bind the exact v4.5 ZIP and a clean repository commit, with independently signed identities and a trusted OS/container sandbox.
