package config

import (
	"os"
	"path/filepath"
	"runtime"
	"strings"
	"testing"
)

func setValidConfigEnvironment(t *testing.T) {
	t.Helper()
	registryPath := filepath.Join(t.TempDir(), "registry.json")
	if err := os.WriteFile(registryPath, []byte(`{"skills":[]}`), 0o600); err != nil {
		t.Fatalf("write registry: %v", err)
	}
	_, source, _, ok := runtime.Caller(0)
	if !ok {
		t.Fatal("runtime.Caller() failed")
	}
	moduleRoot := filepath.Clean(filepath.Join(filepath.Dir(source), "..", ".."))
	t.Setenv("ORCH_API_TOKEN", "test-token")
	t.Setenv("ORCH_REGISTRY_PATH", registryPath)
	t.Setenv("ORCH_ROLE_REGISTRY_PATH", filepath.Join(moduleRoot, "config", "role-registry.json"))
	t.Setenv("ORCH_ROLES_ROOT", filepath.Clean(filepath.Join(moduleRoot, "..", "roles")))
	t.Setenv("ORCH_WORKERS", "4")
	t.Setenv("ORCH_POLL_MILLIS", "300")
	t.Setenv("ORCH_LISTEN_ADDR", "")
}

func TestLoadIncludesAllDisabledDraftRolesAndPreservesFlatSkillRegistry(t *testing.T) {
	setValidConfigEnvironment(t)
	cfg, skills, err := Load()
	if err != nil {
		t.Fatalf("Load() error = %v", err)
	}
	if got := len(cfg.RoleRegistry.Entries); got != 16 {
		t.Fatalf("role registry contains %d entries, want 16", got)
	}
	for roleID, role := range cfg.RoleRegistry.Entries {
		if role.RoleID != roleID || role.Status != "draft" || role.Enabled {
			t.Errorf("unsafe role registry entry: %+v", role)
		}
	}
	if len(skills) != 0 {
		t.Fatalf("flat skill registry contains %d entries, want 0", len(skills))
	}
}

func TestLoadRejectsUnknownRoleFromRoleRegistry(t *testing.T) {
	setValidConfigEnvironment(t)
	_, source, _, _ := runtime.Caller(0)
	moduleRoot := filepath.Clean(filepath.Join(filepath.Dir(source), "..", ".."))
	registryData, err := os.ReadFile(filepath.Join(moduleRoot, "config", "role-registry.json"))
	if err != nil {
		t.Fatal(err)
	}
	registryData = []byte(strings.Replace(string(registryData), "software-construction.role.backend-engineer", "software-construction.role.unlicensed", 1))
	registryPath := filepath.Join(t.TempDir(), "role-registry.json")
	if err := os.WriteFile(registryPath, registryData, 0o600); err != nil {
		t.Fatalf("write role registry: %v", err)
	}
	t.Setenv("ORCH_ROLE_REGISTRY_PATH", registryPath)
	_, _, err = Load()
	if err == nil || !strings.Contains(err.Error(), "unlicensed role_id") {
		t.Fatalf("Load() error = %v, want unlicensed role ID error", err)
	}
}

func TestLoadRejectsMissingRoleRegistry(t *testing.T) {
	setValidConfigEnvironment(t)
	t.Setenv("ORCH_ROLE_REGISTRY_PATH", filepath.Join(t.TempDir(), "missing.json"))
	_, _, err := Load()
	if err == nil || !strings.Contains(err.Error(), "load role registry") {
		t.Fatalf("Load() error = %v, want role registry load error", err)
	}
}

func TestLoadDefaultsToLoopbackListener(t *testing.T) {
	setValidConfigEnvironment(t)
	cfg, _, err := Load()
	if err != nil {
		t.Fatalf("Load() error = %v", err)
	}
	if cfg.ListenAddr != defaultListenAddr {
		t.Fatalf("ListenAddr = %q, want %q", cfg.ListenAddr, defaultListenAddr)
	}
}

func TestLoadAcceptsPollMillisBounds(t *testing.T) {
	for _, value := range []string{"1", "300", "60000"} {
		t.Run(value, func(t *testing.T) {
			setValidConfigEnvironment(t)
			t.Setenv("ORCH_POLL_MILLIS", value)
			cfg, _, err := Load()
			if err != nil {
				t.Fatalf("Load() error = %v", err)
			}
			if cfg.PollMillis <= 0 {
				t.Fatalf("PollMillis = %d, must be positive", cfg.PollMillis)
			}
		})
	}
}

func TestLoadRejectsInvalidPollMillis(t *testing.T) {
	for _, value := range []string{"0", "-1", "60001", "not-a-number"} {
		t.Run(value, func(t *testing.T) {
			setValidConfigEnvironment(t)
			t.Setenv("ORCH_POLL_MILLIS", value)
			_, _, err := Load()
			if err == nil {
				t.Fatalf("Load() accepted ORCH_POLL_MILLIS=%q", value)
			}
			if !strings.Contains(err.Error(), "ORCH_POLL_MILLIS") {
				t.Fatalf("unexpected error: %v", err)
			}
		})
	}
}

func TestLoadRejectsInvalidWorkerCount(t *testing.T) {
	for _, value := range []string{"0", "65", "many"} {
		t.Run(value, func(t *testing.T) {
			setValidConfigEnvironment(t)
			t.Setenv("ORCH_WORKERS", value)
			_, _, err := Load()
			if err == nil {
				t.Fatalf("Load() accepted ORCH_WORKERS=%q", value)
			}
			if !strings.Contains(err.Error(), "ORCH_WORKERS") {
				t.Fatalf("unexpected error: %v", err)
			}
		})
	}
}

func TestLoadRejectsNonLoopbackBindWithoutExplicitOptIn(t *testing.T) {
	setValidConfigEnvironment(t)
	t.Setenv("ORCH_LISTEN_ADDR", "0.0.0.0:8090")
	_, _, err := Load()
	if err == nil || !strings.Contains(err.Error(), "ORCH_ALLOW_NON_LOOPBACK_BIND") {
		t.Fatalf("expected explicit non-loopback bind error, got %v", err)
	}
}

func TestLoadAllowsNonLoopbackBindOnlyWithExplicitOptIn(t *testing.T) {
	setValidConfigEnvironment(t)
	t.Setenv("ORCH_LISTEN_ADDR", "0.0.0.0:8090")
	t.Setenv("ORCH_ALLOW_NON_LOOPBACK_BIND", "true")
	cfg, _, err := Load()
	if err != nil {
		t.Fatalf("Load() error = %v", err)
	}
	if !cfg.AllowNonLoopbackBind {
		t.Fatal("AllowNonLoopbackBind = false, want true")
	}
}

func TestLoadRejectsMalformedListenAddress(t *testing.T) {
	setValidConfigEnvironment(t)
	t.Setenv("ORCH_LISTEN_ADDR", "not-a-host-port")
	_, _, err := Load()
	if err == nil || !strings.Contains(err.Error(), "ORCH_LISTEN_ADDR") {
		t.Fatalf("expected malformed listen address error, got %v", err)
	}
}
