# Data Processing Pipeline Project Profile

> Profile ID: `data-processing-pipeline`  
> Profile version: 1.0.0  
> Status: Reviewed  
> Compatible skill version: functional-auditor 1.2.x  
> Profile category: Primary / Specialized

## 1. Purpose and intended project shape

For ETL/ELT, batch, streaming, event-processing, ingestion, transformation, and scheduled data workflows where the core
product outcome is a derived or transported dataset/event stream.

## 2. Applicability signals and cautions

Signals include source connectors, scheduled jobs, stream processors, transformation stages, data quality checks, sinks,
orchestration definitions, and replay/backfill tooling. A database-backed application is not automatically a pipeline.

## 3. Scope surfaces

| Surface | Candidate review focus |
| --- | --- |
| Ingestion | Source contracts, completeness, schema evolution, late/duplicate input |
| Transformation | Mapping, derivation, filtering, aggregation, ordering, precision and units |
| Data quality | Required fields, validation, rejected/quarantined records, quality rules |
| Lineage and provenance | Source-to-output trace, metadata, batch/run identity |
| Processing lifecycle | Scheduled/running/complete/failed/partial/backfill states |
| Replay and correction | Reprocessing, idempotency, deduplication, historical correction |
| Outputs | Sink contract, partition/window boundaries, downstream consistency |
| Operations visible to users | Run status, alerts, error records, manual recovery where in scope |

## 4. Functional review dimensions

Establish the expected input population and output semantics from authoritative sources. Trace sample records through
ingestion, transformations, rejection, and output. Examine boundary timestamps, late arrivals, duplicate inputs, schema
changes, partial batches, replay, backfill, and deterministic results when relevant. Do not infer acceptable data loss,
ordering, freshness, or quality thresholds.

## 5. Typical evidence sources and claim boundaries

Data contracts, schema definitions, transformation code, mapping specs, orchestration configuration, fixtures, row-level
lineage, run logs, reconciliation reports, quality-rule results, and downstream acceptance. Static transformation code
does not prove production dataset correctness; one successful batch does not prove all partitions, windows, or source
variants.

## 6. Scenario prompts

Consider malformed records, missing source partitions, duplicate events, late data, out-of-order records, schema drift,
partial batch completion, job retry, replay, backfill, changed reference data, empty input, high-volume boundary, and
sink rejection where applicable.

## 7. Integration and external dependencies

Identify data owners, source/sink contracts, schema/version owners, partition and watermark semantics, correlation/run
IDs, reconciliation responsibilities, and downstream consumers.

## 8. Profile limitations and non-goals

Does not certify statistical validity, scientific correctness, privacy/legal compliance, infrastructure scalability, or
data platform security. Domain-specific meaning and acceptable thresholds require authoritative domain sources.

## 9. Report additions

Include a source-to-output lineage sample matrix, run/batch coverage, rejected/partial record handling, and
replay/backfill verification status.

## 10. QA coverage

`QA-16`, `QA-22`.

## 11. Change history

| Version | Date | Change | Reviewer |
| --- | --- | --- | --- |
| 1.0.0 | 2026-12-18 | Initial reviewed profile | functional-auditor maintainers |
