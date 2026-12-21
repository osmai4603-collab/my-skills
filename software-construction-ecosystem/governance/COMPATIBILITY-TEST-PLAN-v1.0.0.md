# Shared Contract Compatibility Test Plan

**Document ID:** `SCE-GOV-TEST-PLAN-001` · **Version:** `1.0.0`  
**Applies to:** GOV-03 / SKL-STD-001 §§16.2–16.4  
**Status:** `READY FOR EXECUTION`

## 1. Purpose

Define repeatable compatibility checks for JSON Schema Draft 2020-12 contracts published by the ecosystem. This plan is an implementation control selected by GOV-03; it does not claim the standard itself mandates a particular test-suite layout.

## 2. Required test classes

| ID | Test class | Minimum assertion |
|---|---|---|
| CT-01 | Schema meta-validation | Schema declares Draft 2020-12 and validates against its meta-schema |
| CT-02 | Positive examples | Every supported example validates |
| CT-03 | Negative examples | Invalid/malformed examples are rejected for the intended reason |
| CT-04 | Producer-consumer | Producer output is accepted by every declared compatible consumer |
| CT-05 | Unknown fields | Behavior matches `additionalProperties` / extension policy |
| CT-06 | Deprecated fields | Compatibility retained during deprecation window; telemetry/warnings where supported |
| CT-07 | Version matrix | Supported versions pass; unsupported versions fail explicitly |
| CT-08 | Breaking-change impact | All known consumers identified and migration path recorded before MAJOR release |
| CT-09 | Security boundary | Untrusted payloads cannot bypass validation or expand scope |
| CT-10 | Regression | Previously valid supported payloads remain valid unless a declared breaking change exists |

## 3. CI requirements

CI must validate every changed schema and example, run positive and negative tests, check local references, and fail on unreviewed contract incompatibility. Runtime boundary validation must be implemented by the consuming integration where relevant; schema validation in CI does not replace runtime validation.

## 4. Release evidence

For each contract release, retain schema ID/version, dialect, test run ID, producer/consumer matrix, results, known limitations, migration notes, approver and release date.
