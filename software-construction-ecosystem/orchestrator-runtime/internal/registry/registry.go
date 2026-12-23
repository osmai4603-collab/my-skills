package registry

import (
	"bytes"
	"encoding/json"
	"errors"
	"fmt"
	"io"
	"os"
	"path/filepath"
	"regexp"
	"strconv"
	"strings"
)

type RoleSkill struct {
	SkillID string `json:"skill_id"`
	Path    string `json:"path"`
}

type RoleInteractionMode struct {
	TargetRole string `json:"target_role"`
	Mode       string `json:"mode"`
	Contract   string `json:"contract"`
}

type RoleRegistryEntry struct {
	RoleID           string                `json:"role_id"`
	Version          string                `json:"version"`
	Status           string                `json:"status"`
	Enabled          bool                  `json:"enabled"`
	ManifestPath     string                `json:"manifest_path"`
	SFIALevel        int                   `json:"sfia_level"`
	PrimaryArchetype string                `json:"primary_archetype"`
	WriteScope       []string              `json:"write_scope"`
	InteractionModes []RoleInteractionMode `json:"interaction_modes"`
	Skills           []RoleSkill           `json:"skills,omitempty"`
}

type RoleRegistry struct {
	Entries map[string]RoleRegistryEntry
}

func (r RoleRegistry) Lookup(roleID string) (RoleRegistryEntry, bool) {
	entry, ok := r.Entries[roleID]
	return entry, ok
}

type roleRegistryDocument struct {
	Roles []roleRegistryEntryDocument `json:"roles"`
}

type roleRegistryEntryDocument struct {
	RoleID       *string `json:"role_id"`
	Version      *string `json:"version"`
	Status       *string `json:"status"`
	Enabled      *bool   `json:"enabled"`
	ManifestPath *string `json:"manifest_path"`
}

type registeredRole struct {
	id  string
	dir string
}

var licensedRoles = []registeredRole{
	{id: "software-construction.role.api-contract-architect", dir: "api-contract-architect"},
	{id: "software-construction.role.backend-engineer", dir: "backend-engineer"},
	{id: "software-construction.role.data-architect", dir: "data-architect"},
	{id: "software-construction.role.delivery-orchestrator", dir: "delivery-orchestrator"},
	{id: "software-construction.role.domain-architect", dir: "domain-architect"},
	{id: "software-construction.role.frontend-engineer", dir: "frontend-engineer"},
	{id: "software-construction.role.migration-evolution-engineer", dir: "migration-evolution-engineer"},
	{id: "software-construction.role.platform-engineer", dir: "platform-engineer"},
	{id: "software-construction.role.product-manager", dir: "product-manager"},
	{id: "software-construction.role.quality-engineer", dir: "quality-engineer"},
	{id: "software-construction.role.requirements-analyst", dir: "requirements-analyst"},
	{id: "software-construction.role.security-engineer", dir: "security-engineer"},
	{id: "software-construction.role.solution-architect", dir: "solution-architect"},
	{id: "software-construction.role.sre-observability-engineer", dir: "sre-observability-engineer"},
	{id: "software-construction.role.system-integrator", dir: "system-integrator"},
	{id: "software-construction.role.ux-ui-designer", dir: "ux-ui-designer"},
}

var (
	skillIDPattern    = regexp.MustCompile(`^software-construction\.skill\.[a-z0-9][a-z0-9.-]*$`)
	targetRolePattern = regexp.MustCompile(`^[a-z0-9][a-z0-9-]*$`)
	skillIDLine       = regexp.MustCompile(`^\s*-\s*skill_id\s*:\s*(.*?)\s*$`)
	pathLine          = regexp.MustCompile(`^(\s+)path\s*:\s*(.*?)\s*$`)
	archetypes        = map[string]struct{}{
		"Design / Specification": {}, "Construction / Implementation": {}, "Audit / Evaluation": {},
		"Orchestration / Workflow": {}, "Diagnostic / Troubleshooting": {}, "Transformation / Migration": {},
		"Advisory / Research": {}, "Authoring / Generation": {},
	}
	jsonFieldNames = map[string]struct{}{
		"roles": {}, "role_id": {}, "version": {}, "status": {}, "enabled": {}, "manifest_path": {},
	}
)

func LoadRoleRegistry(registryPath, rolesRoot string) (RoleRegistry, error) {
	data, err := os.ReadFile(registryPath)
	if err != nil {
		return RoleRegistry{}, fmt.Errorf("read role registry: %w", err)
	}
	return ParseRoleRegistry(data, rolesRoot)
}

func ParseRoleRegistry(data []byte, rolesRoot string) (RoleRegistry, error) {
	if err := rejectDuplicateJSONKeys(data); err != nil {
		return RoleRegistry{}, fmt.Errorf("invalid role registry JSON: %w", err)
	}

	decoder := json.NewDecoder(bytes.NewReader(data))
	decoder.DisallowUnknownFields()
	var document roleRegistryDocument
	if err := decoder.Decode(&document); err != nil {
		return RoleRegistry{}, fmt.Errorf("decode role registry: %w", err)
	}
	if err := requireJSONEOF(decoder); err != nil {
		return RoleRegistry{}, fmt.Errorf("invalid role registry JSON: %w", err)
	}
	if len(document.Roles) != len(licensedRoles) {
		return RoleRegistry{}, fmt.Errorf("role registry must contain exactly %d licensed roles", len(licensedRoles))
	}

	licensed := make(map[string]string, len(licensedRoles))
	for _, role := range licensedRoles {
		licensed[role.id] = role.dir
	}
	root, err := filepath.Abs(rolesRoot)
	if err != nil {
		return RoleRegistry{}, fmt.Errorf("resolve roles root: %w", err)
	}

	result := RoleRegistry{Entries: make(map[string]RoleRegistryEntry, len(licensedRoles))}
	allSkills := make(map[string]string)
	for _, configured := range document.Roles {
		entry, err := configured.value()
		if err != nil {
			return RoleRegistry{}, err
		}
		roleDir, ok := licensed[entry.RoleID]
		if !ok {
			return RoleRegistry{}, fmt.Errorf("unlicensed role_id: %q", entry.RoleID)
		}
		if _, exists := result.Entries[entry.RoleID]; exists {
			return RoleRegistry{}, fmt.Errorf("duplicate role_id: %q", entry.RoleID)
		}
		if entry.Status != "draft" || entry.Enabled {
			return RoleRegistry{}, fmt.Errorf("role %q must remain disabled/draft", entry.RoleID)
		}
		expectedManifest := filepath.ToSlash(filepath.Join(roleDir, "ROLE.yaml"))
		if filepath.ToSlash(filepath.Clean(entry.ManifestPath)) != expectedManifest {
			return RoleRegistry{}, fmt.Errorf("invalid manifest_path for role %q", entry.RoleID)
		}

		rolePath := filepath.Join(root, roleDir)
		manifest := filepath.Join(root, filepath.FromSlash(entry.ManifestPath))
		manifestFields, err := validateManifest(manifest, entry.RoleID, entry.Version)
		if err != nil {
			return RoleRegistry{}, err
		}
		entry.SFIALevel = manifestFields.SFIALevel
		entry.PrimaryArchetype = manifestFields.PrimaryArchetype
		entry.WriteScope = manifestFields.WriteScope
		entry.InteractionModes = manifestFields.InteractionModes
		skills, err := loadRoleSkills(rolePath, entry.RoleID, entry.Version)
		if err != nil {
			return RoleRegistry{}, err
		}
		for _, skill := range skills {
			if otherRole, duplicate := allSkills[skill.SkillID]; duplicate {
				return RoleRegistry{}, fmt.Errorf("skill_id %q is listed for both %q and %q", skill.SkillID, otherRole, entry.RoleID)
			}
			allSkills[skill.SkillID] = entry.RoleID
		}
		entry.Skills = skills
		result.Entries[entry.RoleID] = entry
	}

	for _, role := range licensedRoles {
		if _, exists := result.Entries[role.id]; !exists {
			return RoleRegistry{}, fmt.Errorf("missing licensed role_id: %q", role.id)
		}
	}
	return result, nil
}

func (entry roleRegistryEntryDocument) value() (RoleRegistryEntry, error) {
	if entry.RoleID == nil || entry.Version == nil || entry.Status == nil || entry.Enabled == nil || entry.ManifestPath == nil {
		return RoleRegistryEntry{}, errors.New("role registry entry is missing a required field")
	}
	value := RoleRegistryEntry{
		RoleID:       strings.TrimSpace(*entry.RoleID),
		Version:      strings.TrimSpace(*entry.Version),
		Status:       strings.TrimSpace(*entry.Status),
		Enabled:      *entry.Enabled,
		ManifestPath: strings.TrimSpace(*entry.ManifestPath),
	}
	if value.RoleID == "" || value.Version == "" || value.ManifestPath == "" {
		return RoleRegistryEntry{}, errors.New("role registry entry contains an empty required field")
	}
	return value, nil
}

type roleManifestFields struct {
	SFIALevel        int
	PrimaryArchetype string
	WriteScope       []string
	InteractionModes []RoleInteractionMode
}

func validateManifest(path, roleID, version string) (roleManifestFields, error) {
	info, err := os.Stat(path)
	if err != nil {
		return roleManifestFields{}, fmt.Errorf("role %q manifest unavailable: %w", roleID, err)
	}
	if !info.Mode().IsRegular() {
		return roleManifestFields{}, fmt.Errorf("role %q manifest is not a regular file", roleID)
	}
	data, err := os.ReadFile(path)
	if err != nil {
		return roleManifestFields{}, fmt.Errorf("read role %q manifest: %w", roleID, err)
	}
	top, err := readYAMLTopLevelValues(data, "role_id", "version", "status")
	if err != nil {
		return roleManifestFields{}, fmt.Errorf("read role %q manifest: %w", roleID, err)
	}
	if top["role_id"] != roleID || top["version"] != version || top["status"] != "Draft" {
		return roleManifestFields{}, fmt.Errorf("role %q manifest identity, version, or draft status does not match the registry", roleID)
	}
	fields, err := parseRoleManifestFields(data)
	if err != nil {
		return roleManifestFields{}, fmt.Errorf("read role %q manifest properties: %w", roleID, err)
	}
	return fields, nil
}

func knownInteractionTarget(roleSlug string) bool {
	for _, role := range licensedRoles {
		if strings.TrimPrefix(role.id, "software-construction.role.") == roleSlug {
			return true
		}
	}
	switch roleSlug {
	case "company-owner", "system-requirements-engineer",
		"level-1-functional-gate", "level-2-architectural-gate", "level-3-engineering-gate",
		"level-4-technical-gate", "level-5-operational-gate", "level-6-security-gate", "level-7-productivity-gate":
		return true
	default:
		return false
	}
}

func parseRoleManifestFields(data []byte) (roleManifestFields, error) {
	var fields roleManifestFields
	var inProperties, inAuthority, inWriteScope, inInteractions bool
	var seenSFIA, seenArchetype, seenWriteScope, seenInteractionSection bool
	var currentInteraction *RoleInteractionMode
	writeScopeItemIndent, interactionItemIndent := -1, -1
	seenScope := make(map[string]struct{})
	seenInteractionTuples := make(map[string]struct{})

	for lineNumber, line := range strings.Split(string(data), "\n") {
		if strings.TrimSpace(line) == "" || strings.HasPrefix(strings.TrimSpace(line), "#") {
			continue
		}
		indent := len(line) - len(strings.TrimLeft(line, " \t"))
		trimmed := strings.TrimSpace(line)
		if inWriteScope && strings.HasPrefix(trimmed, "- ") {
			if writeScopeItemIndent == -1 {
				writeScopeItemIndent = indent
			} else if indent != writeScopeItemIndent {
				return roleManifestFields{}, fmt.Errorf("line %d: inconsistent write_scope indentation", lineNumber+1)
			}
			value, err := parseYAMLScalar(strings.TrimPrefix(trimmed, "- "))
			if err != nil {
				return roleManifestFields{}, fmt.Errorf("line %d: invalid write_scope entry: %w", lineNumber+1, err)
			}
			if _, duplicate := seenScope[value]; duplicate {
				return roleManifestFields{}, fmt.Errorf("line %d: duplicate write_scope entry %q", lineNumber+1, value)
			}
			seenScope[value] = struct{}{}
			fields.WriteScope = append(fields.WriteScope, value)
			continue
		}
		if inInteractions && strings.HasPrefix(trimmed, "- ") {
			if interactionItemIndent == -1 || indent == interactionItemIndent {
				if interactionItemIndent == -1 {
					interactionItemIndent = indent
				}
				key, rawValue, ok := strings.Cut(strings.TrimPrefix(trimmed, "- "), ":")
				if !ok || key != "target_role" {
					return roleManifestFields{}, fmt.Errorf("line %d: interaction entry must begin with target_role", lineNumber+1)
				}
				target, err := parseYAMLScalar(rawValue)
				if err != nil {
					return roleManifestFields{}, fmt.Errorf("line %d: invalid interaction target_role: %w", lineNumber+1, err)
				}
				if !targetRolePattern.MatchString(target) {
					return roleManifestFields{}, fmt.Errorf("line %d: invalid interaction target_role %q", lineNumber+1, target)
				}
				fields.InteractionModes = append(fields.InteractionModes, RoleInteractionMode{TargetRole: target})
				currentInteraction = &fields.InteractionModes[len(fields.InteractionModes)-1]
				continue
			}
			return roleManifestFields{}, fmt.Errorf("line %d: inconsistent interaction list indentation", lineNumber+1)
		}
		if inWriteScope && indent > 2 && writeScopeItemIndent == -1 {
			return roleManifestFields{}, fmt.Errorf("line %d: malformed write_scope entry", lineNumber+1)
		}
		if inInteractions && indent > interactionItemIndent {
			if currentInteraction == nil || indent != interactionItemIndent+2 {
				return roleManifestFields{}, fmt.Errorf("line %d: malformed interaction field indentation", lineNumber+1)
			}
			key, rawValue, ok := strings.Cut(trimmed, ":")
			if !ok {
				return roleManifestFields{}, fmt.Errorf("line %d: malformed interaction field", lineNumber+1)
			}
			value, err := parseYAMLScalar(rawValue)
			if err != nil {
				return roleManifestFields{}, fmt.Errorf("line %d: invalid interaction field: %w", lineNumber+1, err)
			}
			switch key {
			case "mode":
				if currentInteraction.Mode != "" {
					return roleManifestFields{}, fmt.Errorf("line %d: duplicate interaction mode", lineNumber+1)
				}
				if value != "Collaboration" && value != "X-as-a-Service" && value != "Facilitation" {
					return roleManifestFields{}, fmt.Errorf("line %d: invalid interaction mode %q", lineNumber+1, value)
				}
				currentInteraction.Mode = value
			case "contract":
				if currentInteraction.Contract != "" {
					return roleManifestFields{}, fmt.Errorf("line %d: duplicate interaction contract", lineNumber+1)
				}
				currentInteraction.Contract = value
			default:
				return roleManifestFields{}, fmt.Errorf("line %d: unknown interaction field %q", lineNumber+1, key)
			}
			continue
		}
		if inInteractions && currentInteraction != nil && indent > interactionItemIndent {
			return roleManifestFields{}, fmt.Errorf("line %d: malformed interaction field indentation", lineNumber+1)
		}
		if indent == 0 {
			key, value, ok := strings.Cut(trimmed, ":")
			if !ok {
				return roleManifestFields{}, fmt.Errorf("line %d: malformed top-level field", lineNumber+1)
			}
			inProperties = key == "properties" && strings.TrimSpace(value) == ""
			inAuthority = key == "authority_and_permissions" && strings.TrimSpace(value) == ""
			inWriteScope = false
			inInteractions = key == "interaction_modes" && strings.TrimSpace(value) == ""
			if inInteractions {
				if seenInteractionSection {
					return roleManifestFields{}, fmt.Errorf("line %d: duplicate interaction_modes", lineNumber+1)
				}
				seenInteractionSection = true
				interactionItemIndent = -1
			}
			currentInteraction = nil
			continue
		}

		if indent == 2 && inProperties {
			key, rawValue, ok := strings.Cut(trimmed, ":")
			if !ok {
				return roleManifestFields{}, fmt.Errorf("line %d: malformed properties field", lineNumber+1)
			}
			switch key {
			case "sfia_level":
				if seenSFIA {
					return roleManifestFields{}, fmt.Errorf("line %d: duplicate sfia_level", lineNumber+1)
				}
				level, err := strconv.Atoi(strings.TrimSpace(rawValue))
				if err != nil || level < 1 || level > 7 {
					return roleManifestFields{}, fmt.Errorf("line %d: sfia_level must be an integer from 1 to 7", lineNumber+1)
				}
				fields.SFIALevel, seenSFIA = level, true
			case "primary_archetype":
				if seenArchetype {
					return roleManifestFields{}, fmt.Errorf("line %d: duplicate primary_archetype", lineNumber+1)
				}
				value, err := parseYAMLScalar(rawValue)
				if err != nil {
					return roleManifestFields{}, fmt.Errorf("line %d: invalid primary_archetype: %w", lineNumber+1, err)
				}
				if _, valid := archetypes[value]; !valid {
					return roleManifestFields{}, fmt.Errorf("line %d: invalid primary_archetype %q", lineNumber+1, value)
				}
				fields.PrimaryArchetype, seenArchetype = value, true
			}
			continue
		}

		if indent == 2 && inAuthority {
			if strings.HasPrefix(trimmed, "- ") {
				continue
			}
			key, rawValue, ok := strings.Cut(trimmed, ":")
			if !ok {
				return roleManifestFields{}, fmt.Errorf("line %d: malformed authority field", lineNumber+1)
			}
			inWriteScope = key == "write_scope" && strings.TrimSpace(rawValue) == ""
			if inWriteScope {
				if seenWriteScope {
					return roleManifestFields{}, fmt.Errorf("line %d: duplicate write_scope", lineNumber+1)
				}
				seenWriteScope = true
			}
			continue
		}

	}

	if !seenSFIA || !seenArchetype || !seenWriteScope || !seenInteractionSection || len(fields.WriteScope) == 0 || len(fields.InteractionModes) == 0 {
		return roleManifestFields{}, errors.New("sfia_level, primary_archetype, write_scope, and interaction_modes are required and non-empty")
	}
	for i := range fields.InteractionModes {
		interaction := &fields.InteractionModes[i]
		if interaction.TargetRole == "" || interaction.Mode == "" || interaction.Contract == "" {
			return roleManifestFields{}, errors.New("each interaction requires target_role, mode, and contract")
		}
		if !knownInteractionTarget(interaction.TargetRole) {
			return roleManifestFields{}, fmt.Errorf("unknown interaction target %q", interaction.TargetRole)
		}
		key := interaction.TargetRole + "\x00" + interaction.Mode + "\x00" + interaction.Contract
		if _, duplicate := seenInteractionTuples[key]; duplicate {
			return roleManifestFields{}, fmt.Errorf("duplicate interaction %q", interaction.TargetRole)
		}
		seenInteractionTuples[key] = struct{}{}
	}
	return fields, nil
}

func loadRoleSkills(rolePath, roleID, version string) ([]RoleSkill, error) {
	indexPath := filepath.Join(rolePath, "skills", "_index.yaml")
	data, err := os.ReadFile(indexPath)
	if err != nil {
		return nil, fmt.Errorf("role %q skill index unavailable: %w", roleID, err)
	}
	top, err := readYAMLTopLevelValues(data, "role_id", "role_version")
	if err != nil {
		return nil, fmt.Errorf("read role %q skill index: %w", roleID, err)
	}
	if top["role_id"] != roleID || top["role_version"] != version {
		return nil, fmt.Errorf("role %q skill index identity or version does not match the registry", roleID)
	}
	skills, err := parseIndexedSkills(data)
	if err != nil {
		return nil, fmt.Errorf("read role %q skills: %w", roleID, err)
	}
	if len(skills) == 0 {
		return nil, fmt.Errorf("role %q has no indexed skills", roleID)
	}

	seen := make(map[string]struct{}, len(skills))
	for _, skill := range skills {
		if !skillIDPattern.MatchString(skill.SkillID) {
			return nil, fmt.Errorf("role %q has invalid or unlicensed skill_id %q", roleID, skill.SkillID)
		}
		if _, duplicate := seen[skill.SkillID]; duplicate {
			return nil, fmt.Errorf("role %q has duplicate skill_id %q", roleID, skill.SkillID)
		}
		seen[skill.SkillID] = struct{}{}

		localPath := strings.TrimSuffix(filepath.ToSlash(skill.Path), "/")
		if !strings.HasPrefix(localPath, "skills/") || !filepath.IsLocal(filepath.FromSlash(localPath)) {
			return nil, fmt.Errorf("role %q has unsafe skill path %q", roleID, skill.Path)
		}
		skillFile := filepath.Join(rolePath, filepath.FromSlash(localPath), "SKILL.md")
		info, err := os.Stat(skillFile)
		if err != nil {
			return nil, fmt.Errorf("role %q skill %q unavailable: %w", roleID, skill.SkillID, err)
		}
		if !info.Mode().IsRegular() {
			return nil, fmt.Errorf("role %q skill %q is not a regular file", roleID, skill.SkillID)
		}
	}
	return skills, nil
}

func parseIndexedSkills(data []byte) ([]RoleSkill, error) {
	var skills []RoleSkill
	seen := make(map[string]struct{})
	var current *RoleSkill
	var skillIndent int
	for lineNumber, line := range strings.Split(string(data), "\n") {
		if match := skillIDLine.FindStringSubmatch(line); match != nil {
			skill, err := parseYAMLScalar(match[1])
			if err != nil {
				return nil, fmt.Errorf("line %d: %w", lineNumber+1, err)
			}
			if _, duplicate := seen[skill]; duplicate {
				return nil, fmt.Errorf("duplicate skill_id %q at line %d", skill, lineNumber+1)
			}
			seen[skill] = struct{}{}
			skills = append(skills, RoleSkill{SkillID: skill})
			current = &skills[len(skills)-1]
			skillIndent = len(line) - len(strings.TrimLeft(line, " \t"))
			continue
		}
		if match := pathLine.FindStringSubmatch(line); match != nil && current != nil {
			indent := len(match[1])
			if indent <= skillIndent {
				continue
			}
			if current.Path != "" {
				return nil, fmt.Errorf("duplicate path for skill_id %q at line %d", current.SkillID, lineNumber+1)
			}
			path, err := parseYAMLScalar(match[2])
			if err != nil {
				return nil, fmt.Errorf("line %d: %w", lineNumber+1, err)
			}
			current.Path = path
		}
	}
	for _, skill := range skills {
		if skill.SkillID == "" || skill.Path == "" {
			return nil, errors.New("skill index entries require skill_id and path")
		}
	}
	return skills, nil
}

func readYAMLTopLevel(path string, keys ...string) (map[string]string, error) {
	data, err := os.ReadFile(path)
	if err != nil {
		return nil, err
	}
	return readYAMLTopLevelValues(data, keys...)
}

func readYAMLTopLevelValues(data []byte, keys ...string) (map[string]string, error) {
	wanted := make(map[string]struct{}, len(keys))
	for _, key := range keys {
		wanted[key] = struct{}{}
	}
	values := make(map[string]string, len(keys))
	for lineNumber, line := range strings.Split(string(data), "\n") {
		if line == "" || strings.TrimSpace(line) == "" || strings.HasPrefix(line, " ") || strings.HasPrefix(line, "\t") {
			continue
		}
		key, rawValue, ok := strings.Cut(line, ":")
		if !ok {
			continue
		}
		if _, expected := wanted[strings.TrimSpace(key)]; !expected {
			continue
		}
		key = strings.TrimSpace(key)
		if _, duplicate := values[key]; duplicate {
			return nil, fmt.Errorf("duplicate top-level field %q at line %d", key, lineNumber+1)
		}
		value, err := parseYAMLScalar(rawValue)
		if err != nil {
			return nil, fmt.Errorf("line %d: %w", lineNumber+1, err)
		}
		values[key] = value
	}
	if len(values) != len(wanted) {
		return nil, errors.New("required top-level fields are missing")
	}
	return values, nil
}

func parseYAMLScalar(value string) (string, error) {
	value = strings.TrimSpace(value)
	if value == "" {
		return "", errors.New("empty scalar")
	}
	if strings.HasPrefix(value, "\"") {
		parsed, err := strconv.Unquote(value)
		if err != nil {
			return "", fmt.Errorf("invalid quoted scalar: %w", err)
		}
		return parsed, nil
	}
	if strings.HasPrefix(value, "'") {
		if len(value) < 2 || !strings.HasSuffix(value, "'") {
			return "", errors.New("invalid single-quoted scalar")
		}
		return strings.ReplaceAll(value[1:len(value)-1], "''", "'"), nil
	}
	if comment := strings.Index(value, " #"); comment >= 0 {
		value = strings.TrimSpace(value[:comment])
	}
	if value == "" {
		return "", errors.New("empty scalar")
	}
	return value, nil
}

func rejectDuplicateJSONKeys(data []byte) error {
	decoder := json.NewDecoder(bytes.NewReader(data))
	if err := consumeJSONValue(decoder); err != nil {
		return err
	}
	return requireJSONEOF(decoder)
}

func consumeJSONValue(decoder *json.Decoder) error {
	token, err := decoder.Token()
	if err != nil {
		return err
	}
	delim, isDelim := token.(json.Delim)
	if !isDelim {
		return nil
	}
	switch delim {
	case '{':
		seen := make(map[string]struct{})
		for decoder.More() {
			keyToken, err := decoder.Token()
			if err != nil {
				return err
			}
			key, ok := keyToken.(string)
			if !ok {
				return errors.New("object key must be a string")
			}
			if _, known := jsonFieldNames[strings.ToLower(key)]; known && key != strings.ToLower(key) {
				return fmt.Errorf("non-canonical JSON field name %q", key)
			}
			if _, duplicate := seen[key]; duplicate {
				return fmt.Errorf("duplicate object key %q", key)
			}
			seen[key] = struct{}{}
			if err := consumeJSONValue(decoder); err != nil {
				return err
			}
		}
		return consumeClosingDelim(decoder, '}')
	case '[':
		for decoder.More() {
			if err := consumeJSONValue(decoder); err != nil {
				return err
			}
		}
		return consumeClosingDelim(decoder, ']')
	default:
		return fmt.Errorf("unexpected JSON delimiter %q", delim)
	}
}

func consumeClosingDelim(decoder *json.Decoder, expected json.Delim) error {
	token, err := decoder.Token()
	if err != nil {
		return err
	}
	if token != expected {
		return fmt.Errorf("expected JSON delimiter %q", expected)
	}
	return nil
}

func requireJSONEOF(decoder *json.Decoder) error {
	var extra json.RawMessage
	if err := decoder.Decode(&extra); !errors.Is(err, io.EOF) {
		if err == nil {
			return errors.New("unexpected data after JSON document")
		}
		return err
	}
	return nil
}
