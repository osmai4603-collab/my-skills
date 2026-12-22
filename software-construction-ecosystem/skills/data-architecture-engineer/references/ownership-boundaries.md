# Domain Ownership & Boundaries — Data Architecture Engineer

## Primary responsibility

إنتاج Data Architecture Baseline يحدد نماذج البيانات وتوزيعها وحدود التخزين والتكامل والقيود والفهارس والمعاملات ودورة حياة البيانات وخطة الترحيل، مع التتبع إلى المتطلبات وقرارات الحل.

## ما تملكه

- Conceptual, Logical and Physical Data Models
- اختيار نمط التخزين وتبريره وفق طبيعة الاستخدام والقيود
- Relational schema design: entities/tables, keys, relationships, constraints, nullability and data types
- Data ownership, system of record, source-of-truth and data boundaries
- Integrity invariants translation into database-enforceable constraints where appropriate
- Transaction boundaries, consistency model and concurrency considerations
- Access-pattern-based indexing and query-shape considerations
- Data lifecycle, retention, archival, deletion and historical/audit data requirements
- Multi-tenancy and isolation design when required
- Schema evolution, migration sequencing, compatibility and recovery design

## Consumes / does not own

- إعادة تعريف معنى Domain Entities أو Business Invariants؛ Domain Modeling owns semantic meaning
- اختيار حدود الخدمات أو نمط النظام العام؛ Solution Architecture owns system-level decisions
- تعريف HTTP/Async API payload contracts; API Contract Engineer owns wire contracts
- كتابة أو تطبيق production migration scripts أو تعديل قاعدة البيانات؛ Backend/Delivery owns execution
- تشغيل destructive migration, production DDL or data backfill without explicit approval
- Security gate verdicts, policy waivers or compliance certification

## Cross-skill handoffs

- Upstream artifacts are consumed by ID and version; this skill does not rewrite their meaning.
- Material ambiguity is sent to the primary owner through `Handoff` with source/evidence references.
- A contributing observation does not transfer artifact ownership.
- If two skills propose conflicting changes to one shared artifact, stop and request the designated artifact owner to resolve the conflict.
