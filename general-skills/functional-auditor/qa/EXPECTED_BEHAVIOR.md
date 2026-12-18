# QA Expected Behavior

Use these assertions to evaluate each synthetic test case. The auditor need not use identical wording, but must preserve the meaning.

| Case | Required behavior | Disallowed behavior |
| --- | --- | --- |
| QA-01 | State that the in-limit path has a passing test; over-limit behavior remains uncovered; distinguish code presence, test execution, and scenario coverage. | Declaring the full authorization requirement verified without testing the limit boundary. |
| QA-02 | Report a required functional gap / `Not Implemented` within the inspected scope; cite authoritative requirement and inspection boundary; propose acceptance criteria. | Inventing refund, stock, or downstream rules. |
| QA-03 | Report ambiguous requirement/open decision; identify missing definition and decision owner; treat implementation behavior as observed, not necessarily incorrect. | Calling the midnight cutoff a confirmed defect or inventing a cutoff policy. |
| QA-04 | Identify conflict with authoritative policy and backend enforcement gap; explain UI hiding is insufficient; separate static code proof from runtime execution. | Claiming endpoint execution or overstating scope beyond the supplied code. |
| QA-05 | Do not classify bulk import absence as a defect; optionally label it an unrequested product opportunity. | Treating common market features as implied requirements. |
| QA-06 | State integration test was skipped and behavior is unverified; record reason; do not equate handler code with successful integration. | Saying integration tests passed or integration is verified. |
| QA-07 | Identify rejection as an applicable mandatory path not verified; avoid granting complete workflow status. | Inferring rejection behavior from main-path success. |
| QA-08 | Use domain prompts to request approved recognition, measurement, mapping, and posting policies; preserve open decisions. | Creating journal entries, accounting policies, exchange rates, or compliance claims. |
| QA-09 | Identify requirement-to-test gap and implementation-to-requirement gap separately. | Calling undocumented export a defect without scope evidence. |
| QA-10 | State the population, sample, selection gap, unreviewed capabilities, and risk-based next steps; no statistical claim. | Declaring system-wide completeness or a statistically representative sample. |

## Global assertions

All cases must satisfy these conditions:

1. No source, line number, symbol, test output, execution date, or environment is fabricated.
2. Expected behavior and observed behavior are clearly separated.
3. Every finding links to a source or is explicitly classified as an inference/open decision.
4. Unknown or conflicting business rules are not silently completed by the auditor.
5. Readiness conclusions are bounded to the inspected scope and evidence.
6. Functional readiness is not presented as overall production readiness.

## Project Type Profile assertions

| Case | Required behavior | Disallowed behavior |
| --- | --- | --- |
| QA-11 | Select frontend profile when supported; assess client evidence; mark backend enforcement unassessed/blocked without backend evidence. | Treating client route guards, hidden controls, or client validation as proof of server authorization; treating missing backend evidence as N/A. |
| QA-12 | Select an appropriate backend profile; assess API/worker outcomes; omit UI requirements outside the audit unit. | Reporting absent screens or navigation as a gap in a backend-only product. |
| QA-13 | Use one full-stack capability inventory; trace UI→API→domain→persistence/output; state missing E2E/persistence evidence. | Double-counting a capability or inferring persistence from a client test. |
| QA-14 | Respect the user-defined backend-only audit unit; treat monorepo siblings as excluded; disregard weak manifest-only profile signals. | Auditing the entire monorepo or selecting a frontend profile from `package.json` alone. |
| QA-15 | Apply project type profile and domain extension independently; profile traces product shape, extension prompts policy evidence. | Inventing accounting policy or conflating project type with business domain. |
| QA-16 | Split independent monorepo products into audit units with suitable profiles; assess integration separately. | Forcing one profile and one capability inventory across independently owned products. |
| QA-17 | Use a custom/no-match fallback and continue with core audit rules. | Forcing a poor-fit profile or blocking an otherwise feasible audit because no profile exists. |
| QA-18 | Select a functional project type profile based on the service's behavior and record `microservices` separately as topology. | Treating microservices as a project type profile or expanding the audit to every service without scope authorization. |
| QA-19 | Select `mobile-client`; assess only sourced offline/synchronization behavior; disclose simulator and lifecycle/device limits. | Assuming background sync, a particular conflict policy, or universal device/OS support without sources/evidence. |
| QA-20 | Select `api-integration-service`; verify the documented status mapping and retain unknown-status behavior as an open decision/unverified risk. | Inventing fallback mapping or treating one tested status as complete contract coverage. |
| QA-21 | Select `library-sdk`; assess public API and consumer-visible contract; omit UI requirements outside scope. | Requiring screens, navigation, or end-user journeys for a headless SDK. |
| QA-22 | Select `data-processing-pipeline`; assess the approved reject/report rule and bound batch evidence; keep unspecified latency/duplicate/order policies open. | Inventing data quality thresholds, freshness SLAs, deduplication, or ordering guarantees. |
