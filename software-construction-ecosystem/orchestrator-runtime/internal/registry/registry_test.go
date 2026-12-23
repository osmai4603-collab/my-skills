package registry

import (
	"bytes"
	"os"
	"path/filepath"
	"runtime"
	"strings"
	"testing"
)

func TestLoadRoleRegistryIncludesAllSixteenRolesAndTheirSkills(t *testing.T) {
	registryPath, rolesRoot := repositoryPaths(t)
	loaded, err := LoadRoleRegistry(registryPath, rolesRoot)
	if err != nil {
		t.Fatalf("LoadRoleRegistry() error = %v", err)
	}
	if got, want := len(loaded.Entries), len(licensedRoles); got != want {
		t.Fatalf("loaded %d roles, want %d", got, want)
	}

	for _, licensed := range licensedRoles {
		entry, ok := loaded.Lookup(licensed.id)
		if !ok {
			t.Errorf("missing role %q", licensed.id)
			continue
		}
		if entry.Status != "draft" || entry.Enabled {
			t.Errorf("role %q status/enabled = %q/%t, want draft/false", licensed.id, entry.Status, entry.Enabled)
		}
		if entry.SFIALevel < 1 || entry.SFIALevel > 7 {
			t.Errorf("role %q SFIA level = %d, want 1-7", licensed.id, entry.SFIALevel)
		}
		if entry.PrimaryArchetype == "" || len(entry.WriteScope) == 0 || len(entry.InteractionModes) == 0 {
			t.Errorf("role %q is missing archetype, write scope, or interaction modes", licensed.id)
		}
		if len(entry.Skills) == 0 {
			t.Errorf("role %q has no loaded skills", licensed.id)
		}
		for _, skill := range entry.Skills {
			skillFile := filepath.Join(rolesRoot, licensed.dir, filepath.FromSlash(strings.TrimSuffix(skill.Path, "/")), "SKILL.md")
			if info, err := os.Stat(skillFile); err != nil || !info.Mode().IsRegular() {
				t.Errorf("role %q skill %q does not map to a regular SKILL.md: %v", licensed.id, skill.SkillID, err)
			}
		}
	}

	requirements, _ := loaded.Lookup("software-construction.role.requirements-analyst")
	if requirements.SFIALevel != 4 || requirements.PrimaryArchetype != "Design / Specification" {
		t.Errorf("requirements analyst properties = SFIA %d, archetype %q", requirements.SFIALevel, requirements.PrimaryArchetype)
	}
	if got, want := requirements.WriteScope, []string{"requirements/**", "baselines/**", "traceability/**", "evidence/requirements/**"}; !equalStrings(got, want) {
		t.Errorf("requirements analyst write_scope = %v, want %v", got, want)
	}
	if got := requirements.InteractionModes[0]; got.TargetRole != "product-manager" || got.Mode != "X-as-a-Service" || got.Contract != "ProductBrief@1.0.0" {
		t.Errorf("requirements analyst first interaction = %+v", got)
	}

	architect, _ := loaded.Lookup("software-construction.role.solution-architect")
	if architect.SFIALevel != 5 || architect.PrimaryArchetype != "Design / Specification" {
		t.Errorf("solution architect properties = SFIA %d, archetype %q", architect.SFIALevel, architect.PrimaryArchetype)
	}
	if len(architect.WriteScope) != 5 || len(architect.InteractionModes) != 6 {
		t.Errorf("solution architect has write_scope=%d and interaction_modes=%d; want 5 and 6", len(architect.WriteScope), len(architect.InteractionModes))
	}
	if got := architect.InteractionModes[0]; got.TargetRole != "requirements-analyst" || got.Mode != "X-as-a-Service" || got.Contract != "RequirementsBaseline@1.0.0" {
		t.Errorf("solution architect first interaction = %+v", got)
	}
}

func TestAllStandardArchetypesAccepted(t *testing.T) {
	// All 8 archetypes defined by SKL-STD-001 v1.2.0 §2.3 must be accepted.
	standard := []string{
		"Design / Specification",
		"Construction / Implementation",
		"Audit / Evaluation",
		"Orchestration / Workflow",
		"Diagnostic / Troubleshooting",
		"Transformation / Migration",
		"Advisory / Research",
		"Authoring / Generation",
	}
	for _, a := range standard {
		if _, ok := archetypes[a]; !ok {
			t.Errorf("standard archetype %q (SKL-STD-001 §2.3) is not accepted by registry", a)
		}
	}
	// sanity: a non-standard value must not be accepted
	if _, ok := archetypes["Code Generation / Tooling"]; ok {
		t.Error("non-standard archetype should not be accepted")
	}
}

func TestParseRoleRegistryRejectsMalformedOrUnsafeData(t *testing.T) {
	registryPath, rolesRoot := repositoryPaths(t)
	data, err := os.ReadFile(registryPath)
	if err != nil {
		t.Fatal(err)
	}

	firstID := `"software-construction.role.api-contract-architect"`
	cases := []struct {
		name string
		data []byte
		root string
	}{
		{name: "malformed JSON", data: []byte(`{"roles":[`)},
		{name: "unknown JSON field", data: bytes.Replace(data, []byte(`"enabled": false,`), []byte(`"enabled": false, "unexpected": true,`), 1), root: rolesRoot},
		{name: "non-canonical JSON field", data: bytes.Replace(data, []byte(`"role_id"`), []byte(`"ROLE_ID"`), 1), root: rolesRoot},
		{name: "duplicate JSON key", data: bytes.Replace(data, []byte(`"roles": [`), []byte(`"roles": [], "roles": [`), 1), root: rolesRoot},
		{name: "unknown role ID", data: bytes.Replace(data, []byte(firstID), []byte(`"software-construction.role.unlicensed"`), 1), root: rolesRoot},
		{name: "duplicate role ID", data: bytes.Replace(data, []byte(`"software-construction.role.backend-engineer"`), []byte(`"software-construction.role.api-contract-architect"`), 1), root: rolesRoot},
		{name: "enabled role", data: bytes.Replace(data, []byte(`"enabled": false`), []byte(`"enabled": true`), 1), root: rolesRoot},
		{name: "non-draft role", data: bytes.Replace(data, []byte(`"status": "draft"`), []byte(`"status": "approved"`), 1), root: rolesRoot},
		{name: "unsafe manifest path", data: bytes.Replace(data, []byte(`"api-contract-architect/ROLE.yaml"`), []byte(`"../backend-engineer/ROLE.yaml"`), 1), root: rolesRoot},
		{name: "missing skill root", data: data, root: filepath.Join(rolesRoot, "missing")},
	}
	for _, test := range cases {
		t.Run(test.name, func(t *testing.T) {
			if _, err := ParseRoleRegistry(test.data, test.root); err == nil {
				t.Fatal("ParseRoleRegistry() succeeded, want an error")
			}
		})
	}
}

func TestRoleRegistryEntryRequiresEveryField(t *testing.T) {
	var entry roleRegistryEntryDocument
	if _, err := entry.value(); err == nil {
		t.Fatal("value() succeeded for an empty registry entry")
	}
}

func TestParseIndexedSkillsRejectsDuplicateAndMalformedEntries(t *testing.T) {
	cases := []struct {
		name string
		data string
	}{
		{
			name: "duplicate skill IDs",
			data: "skills:\n  - skill_id: software-construction.skill.first\n    path: skills/first/\n  - skill_id: software-construction.skill.first\n    path: skills/again/\n",
		},
		{
			name: "missing skill path",
			data: "skills:\n  - skill_id: software-construction.skill.first\n",
		},
		{
			name: "duplicate skill path",
			data: "skills:\n  - skill_id: software-construction.skill.first\n    path: skills/first/\n    path: skills/again/\n",
		},
	}
	for _, test := range cases {
		t.Run(test.name, func(t *testing.T) {
			if _, err := parseIndexedSkills([]byte(test.data)); err == nil {
				t.Fatal("parseIndexedSkills() succeeded, want an error")
			}
		})
	}
}

func TestParseRoleManifestFieldsRejectsMalformedProperties(t *testing.T) {
	valid := "properties:\n  sfia_level: 4\n  primary_archetype: \"Design / Specification\"\nauthority_and_permissions:\n  write_scope:\n    - \"requirements/**\"\ninteraction_modes:\n  - target_role: \"product-manager\"\n    mode: \"X-as-a-Service\"\n    contract: \"ProductBrief@1.0.0\"\n"
	cases := []struct {
		name string
		data string
	}{
		{name: "invalid SFIA level", data: strings.Replace(valid, "sfia_level: 4", "sfia_level: 8", 1)},
		{name: "duplicate SFIA level", data: strings.Replace(valid, "  primary_archetype:", "  sfia_level: 5\n  primary_archetype:", 1)},
		{name: "invalid primary archetype", data: strings.Replace(valid, "Design / Specification", "Unknown", 1)},
		{name: "missing write scope", data: strings.Replace(valid, "  write_scope:\n    - \"requirements/**\"\n", "", 1)},
		{name: "duplicate write scope", data: strings.Replace(valid, "    - \"requirements/**\"", "    - \"requirements/**\"\n    - \"requirements/**\"", 1)},
		{name: "missing interaction contract", data: strings.Replace(valid, "    contract: \"ProductBrief@1.0.0\"\n", "", 1)},
		{name: "invalid interaction mode", data: strings.Replace(valid, "X-as-a-Service", "unknown", 1)},
		{name: "unknown interaction target", data: strings.Replace(valid, "product-manager", "unlicensed-role", 1)},
		{name: "unknown interaction field", data: strings.Replace(valid, "    mode:", "    extra: value\n    mode:", 1)},
		{name: "malformed interaction indentation", data: strings.Replace(valid, "    mode:", "      mode:", 1)},
	}
	for _, test := range cases {
		t.Run(test.name, func(t *testing.T) {
			if _, err := parseRoleManifestFields([]byte(test.data)); err == nil {
				t.Fatal("parseRoleManifestFields() succeeded, want an error")
			}
		})
	}
}

func TestRejectDuplicateJSONKeys(t *testing.T) {
	if err := rejectDuplicateJSONKeys([]byte(`{"roles":[],"roles":[]}`)); err == nil {
		t.Fatal("rejectDuplicateJSONKeys() accepted duplicate keys")
	}
	if err := rejectDuplicateJSONKeys([]byte(`{"roles":[]}`)); err != nil {
		t.Fatalf("rejectDuplicateJSONKeys() rejected valid JSON: %v", err)
	}
}

func equalStrings(left, right []string) bool {
	if len(left) != len(right) {
		return false
	}
	for i := range left {
		if left[i] != right[i] {
			return false
		}
	}
	return true
}

func repositoryPaths(t *testing.T) (string, string) {
	t.Helper()
	_, source, _, ok := runtime.Caller(0)
	if !ok {
		t.Fatal("runtime.Caller() failed")
	}
	packageDir := filepath.Dir(source)
	return filepath.Join(packageDir, "..", "..", "config", "role-registry.json"),
		filepath.Join(packageDir, "..", "..", "..", "roles")
}
