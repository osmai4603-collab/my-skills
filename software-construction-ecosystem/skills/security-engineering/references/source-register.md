# Source Register — Security Engineering

**Register status:** Candidate references; not an adopted compliance baseline.  
**Prepared:** 2026-12-20

The skill must inspect the official source at execution time, record its title, issuing body, version/edition, publication/update date, retrieval date, applicability and clauses used. If a source is unavailable, stale, paywalled or ambiguous, report that limitation and do not fabricate clause-level requirements. The project owner selects binding editions.

| Source | Official URL | Authority/status | Use and limitations | Lifecycle action |
| --- | --- | --- | --- | --- |
| OWASP ASVS 5.0.0 | <https://owasp.org/www-project-application-security-verification-standard/> | Candidate reference; not automatically binding | Stable application security verification requirements; pin exact version/level and verify current stable release. | Review official source/version at execution; record retrieval date and pinned version. |
| OWASP Cheat Sheet Series | <https://cheatsheetseries.owasp.org/> | Candidate reference; not automatically binding | Implementation guidance; select topic-specific sheets and review publication/update dates. | Review official source/version at execution; record retrieval date and pinned version. |
| OWASP Threat Modeling | <https://owasp.org/www-community/Threat_Modeling> | Candidate reference; not automatically binding | Threat-modeling guidance; not a formal certification. | Review official source/version at execution; record retrieval date and pinned version. |
| NIST SP 800-218 SSDF | <https://csrc.nist.gov/pubs/sp/800/218/final> | Candidate reference; not automatically binding | Secure development lifecycle practices. | Review official source/version at execution; record retrieval date and pinned version. |
| CWE | <https://cwe.mitre.org/> | Candidate reference; not automatically binding | Common weakness taxonomy; record identifier and version where applicable. | Review official source/version at execution; record retrieval date and pinned version. |

## Source precedence

1. Applicable law/regulation and binding contractual obligations identified by the authorized project owner.
2. Approved project policies, architecture decisions and explicit acceptance criteria.
3. Adopted standards/specifications at pinned editions.
4. Vendor/product documentation for the actual selected version.
5. Non-normative engineering guidance.

A lower-ranked source cannot silently override a higher-ranked obligation. Record conflicts and request an authorized decision.
