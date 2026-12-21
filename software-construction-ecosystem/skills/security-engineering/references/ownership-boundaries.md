# Ownership and Boundaries — Security Engineering

**Primary owner:** `software-construction.security-engineering`  
**Primary Archetype:** `Design / Specification`  
**Secondary Archetype:** `Construction / Implementation (approved security-specific controls only)`

## In-scope responsibilities

- Threat modeling and trust-boundary analysis
- Security requirements and control specifications
- Design of identity, authorization, validation, secrets, cryptography, privacy and resilience controls
- Approved security-specific shared libraries/configuration
- Controlled security tests within authorized isolated scope
- Dependency and software supply-chain requirements with Platform Delivery
- Residual-risk and exception documentation for accountable owners

## Explicitly out of scope

- Independent QG-6 verdict, certification or risk waiver
- Legal/compliance interpretations or organizational risk acceptance
- Unbounded penetration testing, exploit execution or destructive live-target testing
- General Backend/Frontend feature ownership or CI/CD pipeline ownership
- Changing identity provider, trust model or data classification without approval

## Boundary matrix

| Concern | Accountable owner | Contributing skill | Relationship | Handoff | Prohibited overlap |
| --- | --- | --- | --- | --- | --- |
| Threat model/control design | Security Engineering | Backend/Frontend/Platform | Exclusive | Implementation owners realize approved controls. | Security does not silently own all feature code. |
| Feature implementation | Backend/Frontend | Security Engineering | Primary + Contributing | Security specifies controls and may build bounded shared controls. | Feature owner retains feature code. |
| CI/CD controls | Platform Delivery | Security Engineering | Primary + Contributing | Security sets requirements; Platform implements pipeline. | No pipeline ownership transfer. |
| Security verdict | QG-6 | Security Engineering | Referral | Provide threat/control evidence. | No QG-6 verdict. |
| Risk acceptance | Risk authority | Security Engineering | Referral | Document risk and approver. | No self-approved waiver. |

## Audit independence

QG-6 owns independent security findings and verdicts; Security Engineering supplies threat models, control design and approved-control evidence. Risk acceptance remains with the designated authority. No QG verdict. The seven `software-levels` quality-gate skills retain exclusive ownership of their criteria, findings, scorecards and verdicts. **Do not issue a QG gate verdict.**
