# Source Register — Observability & Operations Engineering

**Register status:** Candidate references; not an adopted compliance baseline.  
**Prepared:** 2026-12-20

The skill must inspect the official source at execution time, record its title, issuing body, version/edition, publication/update date, retrieval date, applicability and clauses used. If a source is unavailable, stale, paywalled or ambiguous, report that limitation and do not fabricate clause-level requirements. The project owner selects binding editions.

| Source | Official URL | Authority/status | Use and limitations | Lifecycle action |
| --- | --- | --- | --- | --- |
| OpenTelemetry Specifications | <https://opentelemetry.io/docs/specs/> | Candidate reference; not automatically binding | Telemetry APIs/SDKs/protocol conventions; pin spec, SDK and exporter versions. | Review official source/version at execution; record retrieval date and pinned version. |
| OpenTelemetry Semantic Conventions | <https://opentelemetry.io/docs/specs/semconv/> | Candidate reference; not automatically binding | Common telemetry attributes; pin semantic convention version. | Review official source/version at execution; record retrieval date and pinned version. |
| Prometheus Documentation | <https://prometheus.io/docs/> | Candidate reference; not automatically binding | Metrics, query and alerting reference when selected. | Review official source/version at execution; record retrieval date and pinned version. |
| Google SRE Book | <https://sre.google/sre-book/table-of-contents/> | Candidate reference; not automatically binding | Non-normative SRE practices, SLIs/SLOs and incident management. | Review official source/version at execution; record retrieval date and pinned version. |
| W3C Trace Context | <https://www.w3.org/TR/trace-context/> | Candidate reference; not automatically binding | Trace context propagation across system boundaries. | Review official source/version at execution; record retrieval date and pinned version. |

## Source precedence

1. Applicable law/regulation and binding contractual obligations identified by the authorized project owner.
2. Approved project policies, architecture decisions and explicit acceptance criteria.
3. Adopted standards/specifications at pinned editions.
4. Vendor/product documentation for the actual selected version.
5. Non-normative engineering guidance.

A lower-ranked source cannot silently override a higher-ranked obligation. Record conflicts and request an authorized decision.
