# Source Register — Quality Engineering

**Register status:** Candidate references; not an adopted compliance baseline.  
**Prepared:** 2026-12-20

The skill must inspect the official source at execution time, record its title, issuing body, version/edition, publication/update date, retrieval date, applicability and clauses used. If a source is unavailable, stale, paywalled or ambiguous, report that limitation and do not fabricate clause-level requirements. The project owner selects binding editions.

| Source | Official URL | Authority/status | Use and limitations | Lifecycle action |
| --- | --- | --- | --- | --- |
| ISO/IEC/IEEE 29119-1:2022 | <https://www.iso.org/standard/81291.html> | Candidate reference; not automatically binding | Software testing concepts and vocabulary; verify the current edition and project access. | Review official source/version at execution; record retrieval date and pinned version. |
| NIST SP 800-218 SSDF | <https://csrc.nist.gov/pubs/sp/800/218/final> | Candidate reference; not automatically binding | Secure software development practices; quality engineering consumes security test requirements without taking Security ownership. | Review official source/version at execution; record retrieval date and pinned version. |
| Go testing package | <https://pkg.go.dev/testing> | Candidate reference; not automatically binding | Go test framework reference when Go Profile is resolved. | Review official source/version at execution; record retrieval date and pinned version. |
| Playwright documentation | <https://playwright.dev/docs/intro> | Candidate reference; not automatically binding | Browser automation reference when selected. | Review official source/version at execution; record retrieval date and pinned version. |
| Google Testing Blog | <https://testing.googleblog.com/> | Candidate reference; not automatically binding | Non-normative testing strategy and engineering practice. | Review official source/version at execution; record retrieval date and pinned version. |

## Source precedence

1. Applicable law/regulation and binding contractual obligations identified by the authorized project owner.
2. Approved project policies, architecture decisions and explicit acceptance criteria.
3. Adopted standards/specifications at pinned editions.
4. Vendor/product documentation for the actual selected version.
5. Non-normative engineering guidance.

A lower-ranked source cannot silently override a higher-ranked obligation. Record conflicts and request an authorized decision.
