package config

import (
	"os"
	"path/filepath"
	"strings"
	"testing"
)

func setValidConfigEnvironment(t *testing.T) {
	t.Helper()
	registryPath := filepath.Join(t.TempDir(), "registry.json")
	if err := os.WriteFile(registryPath, []byte(`{"skills":[]}`), 0o600); err != nil {
		t.Fatalf("write registry: %v", err)
	}
	t.Setenv("ORCH_API_TOKEN", "test-token")
	t.Setenv("ORCH_REGISTRY_PATH", registryPath)
	t.Setenv("ORCH_WORKERS", "4")
	t.Setenv("ORCH_POLL_MILLIS", "300")
	t.Setenv("ORCH_LISTEN_ADDR", "")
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
