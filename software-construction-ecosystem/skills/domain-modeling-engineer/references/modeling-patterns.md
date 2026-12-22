# Domain Modeling Patterns

**Version:** 1.0.0 | **Basis:** supplied DDD study; validate pattern choices against domain evidence.

## Strategic design

- **Domain:** the business/problem area under study.
- **Subdomains:** Core (competitive differentiator), Supporting (necessary but not differentiating), Generic (common capability). Classification is contextual and must include rationale.
- **Bounded Context:** explicit boundary within which a model and language are consistent. It is not automatically a service or database.
- **Ubiquitous Language:** shared, context-specific vocabulary used in conversations, documents and code where appropriate.
- **Context Map:** explicit model of relationships among contexts.

## Tactical design

- **Entity:** identity persists through attribute changes.
- **Value Object:** no independent identity; equality by value; prefer immutability.
- **Aggregate / Root:** consistency boundary; external changes pass through root. Identify true invariants and command scenarios first.
- **Domain Event:** immutable fact in past tense with business meaning.
- **Domain Service:** domain operation not naturally owned by one entity/value object; no infrastructure behavior.
- **Application Service:** coordinates a use case; not a place to hide domain rules.
- **Repository:** collection-like domain abstraction for aggregate roots where needed.
- **Factory:** encapsulates complex valid creation.
- **Module:** organizes concepts; package/module boundaries do not prove Bounded Contexts.

## Anti-patterns to challenge

Forced unification, anemic domain model, God Aggregate, bypassing Aggregate Root, leaking external models without translation, tactical DDD applied to simple CRUD, and treating database tables as domain concepts.

## Decision prompts

For every candidate, ask: What business meaning does it represent? What evidence supports it? What behavior/identity/lifecycle exists? Which invariants must hold together? Which context owns it? What changes independently? What is the simpler alternative?
