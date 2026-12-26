# Evaluation Mutation Briefs — 1.1.0

This directory contains 70 normalized mutation briefs for EPA-S01..EPA-S70. They are **evaluator-only instructions**, not replacements for the official Planner v3.2.0 manifest schema and not stand-alone real project plans.

Create complete, isolated Planner-generated fixtures from these briefs in the separate campaign environment. Never expose this directory, the scenario matrix, expected outcomes or gold-standard oracle to the auditor agent. The evaluator must apply mutations, pin the fixture tree hash and preserve the untouched baseline.

The brief list is registered in `index.json`.
