# Decision Guide — Asynchronous Event Contracts

## Applicability

Use for: Specify event, message, webhook, and asynchronous interaction contracts including delivery and evolution semantics. The design is bounded by the approved scope and by the architecture role's authority in `../../policies/ownership-boundaries.md`.

## Terms and decision checks

- **AsyncAPI channels and message schemas:** define the term in this output only where it is supported by source evidence; record assumptions and unresolved alternatives.
- **Event meaning versus state transfer:** define the term in this output only where it is supported by source evidence; record assumptions and unresolved alternatives.
- **Delivery, ordering, deduplication, replay:** define the term in this output only where it is supported by source evidence; record assumptions and unresolved alternatives.
- **Schema evolution and consumer compatibility:** define the term in this output only where it is supported by source evidence; record assumptions and unresolved alternatives.

Before accepting an option, ask:

1. Which approved requirement, stakeholder concern, policy, or source supports it?
2. What is the accountable owner and the exact boundary of the design decision?
3. What alternative was considered, what trade-off follows, and what evidence could falsify the choice?
4. Which downstream role must implement, approve, or verify it?
5. Does a profile, contract, existing baseline, or other owner's decision conflict? If yes, stop and resolve explicitly.

## Evidence and limits

Record source artifact IDs and versions, file or section references where applicable, retrieval date, and confidence. Separate direct observations from inferences. No missing record is proof that a capability, constraint, or owner does not exist. This guide is a method aid, not an authority to expand scope or issue a verdict.

## Governing references

- `software-construction-ecosystem/standards/SKL-STD-001-v1.2.0.md`
- `software-construction-ecosystem/standards/ROLE-PACKAGE-STANDARD-v1.0.0.md`
- `software-construction-ecosystem/architecture/SKILL_OWNERSHIP_AND_BOUNDARY_MATRIX.md`
- `software-construction-ecosystem/architecture/ARCHITECTURE_DECISIONS.md`
