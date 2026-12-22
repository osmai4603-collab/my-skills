# Legacy Skill to Role Deprecation Index

**Ecosystem target:** `2.0.0`
**Status:** Transitional compatibility mapping
**Policy:** Legacy `skills/` packages remain present and unchanged. This index
does not enable, assess, approve or deprecate a package by itself.

Use the role package and its `skills/_index.yaml` as the current role-oriented
navigation target. The legacy package remains available for historical
references and compatibility until a separate owner approval explicitly removes
or redirects it.

| Legacy skill package | Legacy entry | Current role package | Role skill index |
|---|---|---|---|
| [`api-integration-contract-engineer`](api-integration-contract-engineer/) | [`SKILL.md`](api-integration-contract-engineer/SKILL.md) | [`api-contract-architect`](../roles/api-contract-architect/) | [`skills/_index.yaml`](../roles/api-contract-architect/skills/_index.yaml) |
| [`backend-construction-engineer`](backend-construction-engineer/) | [`SKILL.md`](backend-construction-engineer/SKILL.md) | [`backend-engineer`](../roles/backend-engineer/) | [`skills/_index.yaml`](../roles/backend-engineer/skills/_index.yaml) |
| [`data-architecture-engineer`](data-architecture-engineer/) | [`SKILL.md`](data-architecture-engineer/SKILL.md) | [`data-architect`](../roles/data-architect/) | [`skills/_index.yaml`](../roles/data-architect/skills/_index.yaml) |
| [`domain-modeling-engineer`](domain-modeling-engineer/) | [`SKILL.md`](domain-modeling-engineer/SKILL.md) | [`domain-architect`](../roles/domain-architect/) | [`skills/_index.yaml`](../roles/domain-architect/skills/_index.yaml) |
| [`frontend-construction-engineer`](frontend-construction-engineer/) | [`SKILL.md`](frontend-construction-engineer/SKILL.md) | [`frontend-engineer`](../roles/frontend-engineer/) | [`skills/_index.yaml`](../roles/frontend-engineer/skills/_index.yaml) |
| [`observability-operations-engineering`](observability-operations-engineering/) | [`SKILL.md`](observability-operations-engineering/SKILL.md) | [`sre-observability-engineer`](../roles/sre-observability-engineer/) | [`skills/_index.yaml`](../roles/sre-observability-engineer/skills/_index.yaml) |
| [`platform-delivery-engineering`](platform-delivery-engineering/) | [`SKILL.md`](platform-delivery-engineering/SKILL.md) | [`platform-engineer`](../roles/platform-engineer/) | [`skills/_index.yaml`](../roles/platform-engineer/skills/_index.yaml) |
| [`quality-engineering`](quality-engineering/) | [`SKILL.md`](quality-engineering/SKILL.md) | [`quality-engineer`](../roles/quality-engineer/) | [`skills/_index.yaml`](../roles/quality-engineer/skills/_index.yaml) |
| [`security-engineering`](security-engineering/) | [`SKILL.md`](security-engineering/SKILL.md) | [`security-engineer`](../roles/security-engineer/) | [`skills/_index.yaml`](../roles/security-engineer/skills/_index.yaml) |
| [`software-construction-orchestrator`](software-construction-orchestrator/) | [`SKILL.md`](software-construction-orchestrator/SKILL.md) | [`delivery-orchestrator`](../roles/delivery-orchestrator/) | [`skills/_index.yaml`](../roles/delivery-orchestrator/skills/_index.yaml) |
| [`solution-architecture-engineer`](solution-architecture-engineer/) | [`SKILL.md`](solution-architecture-engineer/SKILL.md) | [`solution-architect`](../roles/solution-architect/) | [`skills/_index.yaml`](../roles/solution-architect/skills/_index.yaml) |
| [`system-integration-engineer`](system-integration-engineer/) | [`SKILL.md`](system-integration-engineer/SKILL.md) | [`system-integrator`](../roles/system-integrator/) | [`skills/_index.yaml`](../roles/system-integrator/skills/_index.yaml) |
| [`system-requirements-engineer`](system-requirements-engineer/) | [`SKILL.md`](system-requirements-engineer/SKILL.md) | [`requirements-analyst`](../roles/requirements-analyst/) | [`skills/_index.yaml`](../roles/requirements-analyst/skills/_index.yaml) |
| [`transformation-migration-engineer`](transformation-migration-engineer/) | [`SKILL.md`](transformation-migration-engineer/SKILL.md) | [`migration-evolution-engineer`](../roles/migration-evolution-engineer/) | [`skills/_index.yaml`](../roles/migration-evolution-engineer/skills/_index.yaml) |
| [`ux-ui-design-engineer`](ux-ui-design-engineer/) | [`SKILL.md`](ux-ui-design-engineer/SKILL.md) | [`ux-ui-designer`](../roles/ux-ui-designer/) | [`skills/_index.yaml`](../roles/ux-ui-designer/skills/_index.yaml) |

## Migration rules

1. Preserve legacy package identifiers in historical references unless DEC-003
   migration work under P5 requires an explicit compatibility change.
2. Resolve new work through a role package and its versioned `_index.yaml`
   skill entries.
3. Keep old package lifecycle, capability, and Runtime status unchanged unless
   a separate approved registry migration updates it.
4. Do not interpret role-package presence or this mapping as capability
   assessment, independent evaluation, production approval, or QG verdict.
