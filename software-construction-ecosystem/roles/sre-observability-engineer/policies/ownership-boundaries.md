# Ownership boundaries — SRE Observability Engineer

## Sole owned outputs
The indexed skills exclusively own the artifacts in `skills/_index.yaml` and `contracts/produces.yaml`; primary owner is `sre-observability-engineer`. No second role may silently redefine these outputs.

## Consumed, contributed, and referred
This role consumes versioned inputs and returns incompatibilities to their named owners. It collaborates with implementation and orchestration through traceable contracts and handoffs. `QG-5` receives build/design evidence only. The independent gate owner controls findings, evaluation, exceptions, and verdict. Product/service owners retain production decisions, risk acceptance, and release authorization.

Do not silently modify an upstream artifact or transfer ownership via handoff. When overlap or an unknown owner is found, record contributor, owner, and requested decision; set BLOCKED until resolved.
