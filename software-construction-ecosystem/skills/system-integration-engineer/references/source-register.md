# Source Register — System Integration Engineer

**Register status:** Candidate references; not an adopted compliance baseline.  
**Prepared:** 2026-12-20

The skill must inspect the official source at execution time, record its title, issuing body, version/edition, publication/update date, retrieval date, applicability and clauses used. If a source is unavailable, stale, paywalled or ambiguous, report that limitation and do not fabricate clause-level requirements. The project owner selects binding editions.

| Source | Official URL | Authority/status | Use and limitations | Lifecycle action |
| --- | --- | --- | --- | --- |
| OpenAPI Specification | <https://spec.openapis.org/oas/latest.html> | Candidate reference; not automatically binding | HTTP API description; resolve exact version used by the contract. | Review official source/version at execution; record retrieval date and pinned version. |
| AsyncAPI Specification | <https://www.asyncapi.com/docs/reference/specification/latest> | Candidate reference; not automatically binding | Asynchronous API description; resolve exact version and bindings. | Review official source/version at execution; record retrieval date and pinned version. |
| CloudEvents | <https://github.com/cloudevents/spec> | Candidate reference; not automatically binding | Event envelope interoperability; pin released spec version and selected bindings. | Review official source/version at execution; record retrieval date and pinned version. |
| RFC 9110 HTTP Semantics | <https://www.rfc-editor.org/rfc/rfc9110> | Candidate reference; not automatically binding | HTTP semantics and method/status behavior. | Review official source/version at execution; record retrieval date and pinned version. |
| RFC 9457 Problem Details | <https://www.rfc-editor.org/rfc/rfc9457> | Candidate reference; not automatically binding | HTTP API error representation. | Review official source/version at execution; record retrieval date and pinned version. |
| W3C Trace Context | <https://www.w3.org/TR/trace-context/> | Candidate reference; not automatically binding | Distributed trace context propagation. | Review official source/version at execution; record retrieval date and pinned version. |

## Source precedence

1. Applicable law/regulation and binding contractual obligations identified by the authorized project owner.
2. Approved project policies, architecture decisions and explicit acceptance criteria.
3. Adopted standards/specifications at pinned editions.
4. Vendor/product documentation for the actual selected version.
5. Non-normative engineering guidance.

A lower-ranked source cannot silently override a higher-ranked obligation. Record conflicts and request an authorized decision.
