# Scenario Fixture Pack

This directory contains 56 deterministic mutation briefs, one for each EPA-S01..EPA-S56 scenario. They are **test instructions**, not replacements for the official Planner v3.2.0 manifest schema and not stand-alone real project plans.

For each run:

1. Start from a validated, isolated planner-generated baseline fixture compatible with `execution-plan-engineering@3.2.0`.
2. Apply only the mutation described in the scenario JSON; preserve the unmodified baseline.
3. Record the exact resulting fixture path and SHA-256 in the result record.
4. Ask the auditor to assess the mutated plan read-only.
5. Preserve the raw response, `audit-report.json`, validator output and independent reviewer decision.

The fixture hash must be calculated after applying the mutation. Scenarios may share a baseline, but each mutation must be isolated so that one scenario cannot contaminate another.
