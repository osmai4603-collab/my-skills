# الملكية والتداخل (Ownership & Overlap) Analysis — solution-architecture-engineer

| Area | This skill | Neighbor | Boundary |
|---|---|---|---|
| Requirements | consumes | SRE owns | no requirement invention/approval |
| Domain semantics | consumes | DME owns | no ubiquitous-language ownership |
| Data design | architectural constraints only | Data Architecture owns | no physical schema/index/DDL |
| API contracts | interface boundaries only | API Integration owns | no endpoint field-level contract |
| Backend/Frontend | constraints/handoffs | BE/FE own | no code |
| Security | security constraints/risk input | Security/QG-6 own | no SC-05 verdict |
| Platform/Obs | operability constraints | Platform/Obs own | no IaC/runtime changes |
| Quality gates | evidence producer | QG owners own | no gate verdict |
