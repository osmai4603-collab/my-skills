# Mobile Client Project Profile

> Profile ID: `mobile-client`  
> Profile version: 1.0.0  
> Status: Reviewed  
> Compatible skill version: functional-auditor 1.2.x  
> Profile category: Primary / Component

## 1. Purpose and intended project shape

For native and cross-platform mobile applications where app lifecycle, device capabilities, connectivity, and mobile
interaction affect user-visible functions.

## 2. Applicability signals and cautions

Confirm a mobile application is in the agreed scope. A responsive website is generally better assessed with
`frontend-client` unless installed-app behaviors are material.

## 3. Scope surfaces

| Surface | Candidate review focus |
| --- | --- |
| Navigation and lifecycle | Cold/warm start, background/resume, process termination, deep links, navigation restoration |
| Forms and local state | Input, validation, draft retention, interrupted workflows |
| Permissions and device features | User consent, denial, revocation, unavailable capability, fallback behavior |
| Connectivity | Online/offline transitions, timeout, retry, sync conflicts, stale data |
| Notifications | Trigger, receipt, deep-link destination, user-visible status |
| Local data | Cache/offline representation, synchronization, correction, and deletion behavior |
| App release/version behavior | Upgrade paths and compatibility where functional behavior changes |

## 4. Functional review dimensions

Consider device permission granted/denied/revoked, connection lost/restored, app backgrounded or terminated during a
workflow, duplicate action after retry, deep-link entry, notification tap, and upgrade with pending local work. Confirm
expected behavior from requirements; do not assume offline support or background execution is required.

## 5. Typical evidence sources and claim boundaries

Mobile requirements, platform behavior specifications, app navigation/state code, device/integration tests, test-device
matrix, network traces, notification fixtures, and release acceptance reports. Simulator tests do not necessarily prove
behavior on all physical devices or OS versions; source code does not prove runtime lifecycle behavior.

## 6. Scenario prompts

Use the applicable prompts from Section 4 plus authentication/session expiry, device rotation or window resize where
relevant, permission changes in settings, local storage exhaustion, and synchronization conflict.

## 7. Integration and external dependencies

Review APIs, push-notification providers, identity providers, OS services, and local persistence as functional
dependencies. Identify which outcomes are user-visible and which require server-side verification.

## 8. Profile limitations and non-goals

Does not certify mobile security, privacy-law compliance, store-policy compliance, battery/performance, or complete
device/OS compatibility.

## 9. Report additions

Include a device/OS/test-environment coverage note and a lifecycle/connectivity scenario matrix.

## 10. QA coverage

`QA-19`.

## 11. Change history

| Version | Date | Change | Reviewer |
| --- | --- | --- | --- |
| 1.0.0 | 2026-12-18 | Initial reviewed profile | functional-auditor maintainers |
