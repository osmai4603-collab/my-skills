# Library and SDK Project Profile

> Profile ID: `library-sdk`  
> Profile version: 1.0.0  
> Status: Reviewed  
> Compatible skill version: functional-auditor 1.2.x  
> Profile category: Primary / Specialized

## 1. Purpose and intended project shape

For reusable libraries, packages, frameworks, SDKs, and developer-facing modules consumed by other software. The primary
user is often a developer or calling application rather than an end user.

## 2. Applicability signals and cautions

Signals include published package manifests, exported modules, public interfaces, versioned releases, consumer examples,
and compatibility guarantees. Internal-only modules may instead be assessed as part of their host application.

## 3. Scope surfaces

| Surface | Candidate review focus |
| --- | --- |
| Public API | Exported symbols, parameters, return values, errors, defaults, lifecycle |
| Consumer workflows | Installation, initialization, configuration, primary operations, teardown |
| Contract behavior | Validation, invariants, deterministic outcomes, side effects |
| Compatibility | Version changes, deprecation, behavior stability, platform/runtime support as declared |
| Errors and recovery | Error meaning, retryability, cleanup, partial operation outcomes |
| Documentation examples | Whether documented examples and guides match actual public behavior |

## 4. Functional review dimensions

Assess consumer-observable behavior from the public contract. Trace public operations to implementation and tests.
Review default behavior, invalid usage, resource lifecycle, concurrency semantics when promised, error taxonomy, and
upgrade compatibility against explicit support policy. Do not assume semver guarantees or supported platforms unless the
project declares them.

## 5. Typical evidence sources and claim boundaries

Public API docs, exported symbols, package metadata, contract tests, consumer tests, examples, changelogs, release
policy, and compatibility test runs. An internal unit test does not alone prove consumer experience; generated
documentation does not prove implementation matches it.

## 6. Scenario prompts

Consider, where applicable: valid initialization, missing configuration, invalid inputs, unsupported version, repeated
call, concurrent call, partial failure, resource cleanup, backward compatibility, deprecated API use, and example
project execution.

## 7. Integration and external dependencies

Identify supported runtimes, host applications, service dependencies, and compatibility boundaries. Distinguish behavior
guaranteed by the library from behavior delegated to the consumer.

## 8. Profile limitations and non-goals

Does not certify package supply-chain security, performance, memory safety, licensing, or every downstream integration.
It does not require a GUI or end-user journey where none exists.

## 9. Report additions

Include a public operation coverage matrix and a consumer-contract compatibility summary.

## 10. QA coverage

`QA-16`, `QA-21`.

## 11. Change history

| Version | Date | Change | Reviewer |
| --- | --- | --- | --- |
| 1.0.0 | 2026-12-18 | Initial reviewed profile | functional-auditor maintainers |
