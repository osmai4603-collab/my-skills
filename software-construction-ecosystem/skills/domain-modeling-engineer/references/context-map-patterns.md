# Context Map Relationship Patterns

**Version:** 1.0.0

Record source context, target context, direction, pattern, ownership, model dependency, translation, change coordination, evidence and unresolved risks for every relationship.

| Pattern | Relationship | Modeling guidance |
|---|---|---|
| Partnership | Symmetric | Shared planning and coordinated change; record mutual commitments. |
| Shared Kernel | Symmetric | Small explicitly shared model; identify joint ownership and change approval. |
| Customer-Supplier | Upstream → Downstream | Supplier roadmap and consumer influence/negotiation are explicit. |
| Conformist | Upstream → Downstream | Downstream adopts upstream model; record accepted coupling. |
| Anti-Corruption Layer | Downstream protects own model | Record translation responsibility and semantic mapping; implementation excluded. |
| Open Host Service | Upstream serves multiple consumers | Record service owner and stable published capability at semantic level. |
| Published Language | Shared exchange language | Record schema/language owner and version; technical contract belongs to API/integration owner. |
| Separate Ways | No integration | Record conscious decision, rationale and consequences. |

Do not infer a pattern from a technology. ACL is a semantic isolation strategy, not necessarily a standalone service. OHS and Published Language can coexist. Record multiple patterns only when the relationship genuinely exhibits them.
