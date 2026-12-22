# Source Register — Platform Delivery Engineering

**Register status:** Candidate references; not an adopted compliance baseline.  
**Prepared:** 2026-12-20

The skill must inspect the official source at execution time, record its title, issuing body, version/edition, publication/update date, retrieval date, applicability and clauses used. If a source is unavailable, stale, paywalled or ambiguous, report that limitation and do not fabricate clause-level requirements. The project owner selects binding editions.

| Source | Official URL | Authority/status | Use and limitations | Lifecycle action |
| --- | --- | --- | --- | --- |
| SLSA Specification | <https://slsa.dev/spec/> | Candidate reference; not automatically binding | Supply-chain security framework; select target level and exact version deliberately. | Review official source/version at execution; record retrieval date and pinned version. |
| Open Container Initiative | <https://opencontainers.org/> | Candidate reference; not automatically binding | Container image/runtime/distribution standards; pin relevant OCI specifications. | Review official source/version at execution; record retrieval date and pinned version. |
| Kubernetes Documentation | <https://kubernetes.io/docs/> | Candidate reference; not automatically binding | Only applicable when Kubernetes is in the resolved platform profile. | Review official source/version at execution; record retrieval date and pinned version. |
| NIST SP 800-218 SSDF | <https://csrc.nist.gov/pubs/sp/800/218/final> | Candidate reference; not automatically binding | Secure build/release lifecycle practices. | Review official source/version at execution; record retrieval date and pinned version. |
| OpenSSF Best Practices | <https://bestpractices.coreinfrastructure.org/> | Candidate reference; not automatically binding | Optional project hygiene reference; record badge/version/status if used. | Review official source/version at execution; record retrieval date and pinned version. |

## Source precedence

1. Applicable law/regulation and binding contractual obligations identified by the authorized project owner.
2. Approved project policies, architecture decisions and explicit acceptance criteria.
3. Adopted standards/specifications at pinned editions.
4. Vendor/product documentation for the actual selected version.
5. Non-normative engineering guidance.

A lower-ranked source cannot silently override a higher-ranked obligation. Record conflicts and request an authorized decision.
