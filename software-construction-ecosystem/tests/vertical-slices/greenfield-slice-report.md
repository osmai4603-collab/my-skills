# Greenfield vertical-slice fixture — AC-015

## Outcome

**PASS — reproducible simulated contract slice.** The fixture traces a proposed
shift-handover feature from `ProductBrief@1.0.0` through a requirement and
baseline, architecture decision and design, API contract, an explicitly
not-implemented implementation record, and a schema-check `ValidationResult`.
All six handoffs and the ProductBrief's embedded handoff disposition are
`accepted`, with explicit artifact references.

This is a contract and routing simulation, **not an actual product
implementation**. Acceptance means only that the fixture's described receiver
accepts the cited input for the stated simulation purpose. It is not business
approval, a quality-gate verdict, release authorization, or evidence of product
behavior.

## Reproduction and results

From the repository root, run:

```sh
software-construction-ecosystem/.venv/bin/python -m unittest discover -s software-construction-ecosystem/tests/vertical-slices/greenfield-fixtures -p 'test_*.py' -v
```

**Result:** `Ran 7 tests` — `OK`. The harness validated all 8 artifact JSON
contracts, all 6 handoff JSON records (14 contract instances) against their
repository schemas, and the `qg-referrals.json` audit-referral mapping to `QG-1..QG-6`. It checks each schema with `Draft202012Validator.check_schema`,
validates instances with `Draft202012Validator` and `FormatChecker`, and checks
schema version, traceability, explicit/resolving refs, role sequence, accepted
states, supporting content refs, and the implementation limitation markers.

The result is specific to this command and fixture. It does not represent a
runtime, integration, security, performance, or product acceptance test.

## Artifact inventory

All paths below are relative to `greenfield-fixtures/`.

| Artifact | Contract and ID | Producer / fixture status | Schema |
|---|---|---|---|
| `artifacts/product-brief.json` | `software-construction.ProductBrief@1.0.0` · `PB-HANDOVER-001` | product-manager · draft | `product-brief.schema.json` |
| `artifacts/requirement.json` | `software-construction.Requirement@2.0.0` · `REQ-HANDOVER-001` | requirements-analyst · proposed, not assessed | `requirement-v2.schema.json` |
| `artifacts/requirements-baseline.json` | `software-construction.RequirementsBaseline@1.0.0` · `RB-HANDOVER-001` | requirements-analyst · draft, partial traceability | `requirements-baseline.schema.json` |
| `artifacts/architecture-decision.json` | `ArchitectureDecision@1.0.0` · `ADR-HANDOVER-001` | solution-architect · proposed | `architecture-decision.schema.json` |
| `artifacts/design-artifact.json` | `DesignArtifact@1.0.0` · `ART-HANDOVER-001` | solution-architect · proposed | `design-artifact.schema.json` |
| `artifacts/api-contract.json` | `software-construction.APIContractArtifact@1.0.0` · `API-HANDOVER-001` | api-contract-architect · proposed, not assessed | `api-contract-artifact.schema.json` |
| `artifacts/implementation-artifact.json` | `software-construction.ImplementationArtifact@1.0.0` · `IMPL-HANDOVER-001` | backend-engineer · **Not Implemented**, **Not Assessed** | `implementation-artifact.schema.json` |
| `artifacts/validation-result.json` | `ValidationResult@1.0.0` · `VAL-HANDOVER-FIXTURE-001` | quality-engineer · passed schema/fixture checks only | `validation-result.schema.json` |

Supporting descriptions are in `notes/design-outline.md`,
`notes/api-outline.md`, and `notes/implementation-not-performed.md`. The API
outline is not a normative OpenAPI document. The implementation note explicitly
records that no source code, executable service, database, deployment, or
behavioral test was created.

## Handoff inventory

Every record is schema-valid, has status `accepted`, contains artifact refs with
contract identity and version, and has no open items. The JSON files contain the
full refs and receiver rationale.

| Record | Transfer | Explicit artifact refs |
|---|---|---|
| `handoffs/01-product-to-requirements.json` · `HOF-HANDOVER-01` | product-manager → requirements-analyst | `artifacts/product-brief.json#software-construction.ProductBrief@1.0.0:PB-HANDOVER-001` |
| `handoffs/02-requirements-to-architecture.json` · `HOF-HANDOVER-02` | requirements-analyst → solution-architect | `artifacts/requirement.json#software-construction.Requirement@2.0.0:REQ-HANDOVER-001`; `artifacts/requirements-baseline.json#software-construction.RequirementsBaseline@1.0.0:RB-HANDOVER-001` |
| `handoffs/03-architecture-to-api.json` · `HOF-HANDOVER-03` | solution-architect → api-contract-architect | `artifacts/requirements-baseline.json#software-construction.RequirementsBaseline@1.0.0:RB-HANDOVER-001`; `artifacts/architecture-decision.json#ArchitectureDecision@1.0.0:ADR-HANDOVER-001`; `artifacts/design-artifact.json#DesignArtifact@1.0.0:ART-HANDOVER-001` |
| `handoffs/04-api-to-backend.json` · `HOF-HANDOVER-04` | api-contract-architect → backend-engineer | `artifacts/requirement.json#software-construction.Requirement@2.0.0:REQ-HANDOVER-001`; `artifacts/architecture-decision.json#ArchitectureDecision@1.0.0:ADR-HANDOVER-001`; `artifacts/api-contract.json#software-construction.APIContractArtifact@1.0.0:API-HANDOVER-001` |
| `handoffs/05-backend-to-quality.json` · `HOF-HANDOVER-05` | backend-engineer → quality-engineer | `artifacts/implementation-artifact.json#software-construction.ImplementationArtifact@1.0.0:IMPL-HANDOVER-001`; `artifacts/api-contract.json#software-construction.APIContractArtifact@1.0.0:API-HANDOVER-001` |
| `handoffs/06-quality-to-orchestrator.json` · `HOF-HANDOVER-06` | quality-engineer → delivery-orchestrator | `artifacts/validation-result.json#ValidationResult@1.0.0:VAL-HANDOVER-FIXTURE-001`; `artifacts/implementation-artifact.json#software-construction.ImplementationArtifact@1.0.0:IMPL-HANDOVER-001` |

## Limitations

- No product source or executable behavior is supplied or claimed. The passed
  `ValidationResult` covers only contract-schema and fixture-reference checks.
- The fixture input is synthetic; stakeholder authority, business approval,
  profile resolution, security design, deployment, and real evidence are absent.
- Existing schemas require legacy skill identifiers in some artifact fields
  (`system-requirements-engineer`, `api-integration-contract-engineer`, and
  `backend-construction-engineer`). The handoff records use the current role
  package IDs. This fixture follows each existing contract; it does not change
  those contracts or claim the identifiers are aliases beyond this handoff
  mapping.
