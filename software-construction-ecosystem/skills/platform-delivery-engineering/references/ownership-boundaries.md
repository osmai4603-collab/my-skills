# Ownership and Boundaries — Platform Delivery Engineering

**Primary owner:** `software-construction.platform-delivery-engineering`  
**Primary Archetype:** `Construction / Implementation`  
**Secondary Archetype:** `None`

## In-scope responsibilities

- Build/package/release automation and pipeline components
- CI/CD pipelines and environment promotion
- Container image definitions and deployment manifests
- Infrastructure as Code and environment templates
- Artifact identity, provenance, signing and retention integration
- Rollout, rollback/roll-forward automation assets
- Configuration drift detection and environment provisioning

## Explicitly out of scope

- Application business/domain/API code
- Owning test strategy or test case semantics
- Defining security policy or issuing QG-4/QG-6 verdicts
- Production on-call, business release approval or incident command
- Production deployment, destructive infrastructure apply or secret-value handling without specific authorization

## Boundary matrix

| Concern | Accountable owner | Contributing skill | Relationship | Handoff | Prohibited overlap |
| --- | --- | --- | --- | --- | --- |
| Test stages | Quality Engineering | Platform Delivery | Primary + Contributing | QE defines test criteria; Platform encodes pipeline stages. | No test strategy ownership. |
| Security pipeline controls | Security Engineering | Platform Delivery | Primary + Contributing | Security defines; Platform implements wiring. | No security policy takeover. |
| Application build outputs | Backend/Frontend | Platform Delivery | Shared Context | Application owners define outputs; Platform packages them. | No application architecture changes. |
| Technical readiness verdict | QG-4 | Platform Delivery | Referral | Provide delivery evidence. | No QG-4 verdict. |

## Audit independence

QG-4 owns technical delivery readiness; QG-5 operations and QG-6 security remain independent. Platform Delivery emits build, artifact, infrastructure and deployment evidence only. No QG verdict. The seven `software-levels` quality-gate skills retain exclusive ownership of their criteria, findings, scorecards and verdicts. **Do not issue a QG gate verdict.**
