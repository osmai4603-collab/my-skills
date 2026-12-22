package config

import (
	"encoding/json"
	"errors"
	"fmt"
	"net"
	"os"
	"strconv"
	"strings"

	"github.com/software-construction/orchestrator-runtime/internal/model"
	roleregistry "github.com/software-construction/orchestrator-runtime/internal/registry"
)

const (
	defaultListenAddr = "127.0.0.1:8090"
	minPollMillis     = 1
	maxPollMillis     = 60_000
)

type Config struct {
	ListenAddr             string
	DataDir                string
	RegistryPath           string
	RoleRegistryPath       string
	RolesRoot              string
	RoleRegistry           roleregistry.RoleRegistry
	APIToken               string
	WorkerCount            int
	PollMillis             int
	AllowInsecureLocalHTTP bool
	AllowNonLoopbackBind   bool
}

func Load() (Config, map[string]model.SkillConfig, error) {
	workers, err := envInt("ORCH_WORKERS", 4)
	if err != nil {
		return Config{}, nil, err
	}
	pollMillis, err := envInt("ORCH_POLL_MILLIS", 300)
	if err != nil {
		return Config{}, nil, err
	}

	c := Config{
		ListenAddr:             env("ORCH_LISTEN_ADDR", defaultListenAddr),
		DataDir:                env("ORCH_DATA_DIR", "./var"),
		RegistryPath:           env("ORCH_REGISTRY_PATH", "./config/skill-registry.json"),
		RoleRegistryPath:       env("ORCH_ROLE_REGISTRY_PATH", "./config/role-registry.json"),
		RolesRoot:              env("ORCH_ROLES_ROOT", "../roles"),
		APIToken:               os.Getenv("ORCH_API_TOKEN"),
		WorkerCount:            workers,
		PollMillis:             pollMillis,
		AllowInsecureLocalHTTP: strings.EqualFold(os.Getenv("ORCH_ALLOW_INSECURE_LOCAL_HTTP"), "true"),
		AllowNonLoopbackBind:   strings.EqualFold(os.Getenv("ORCH_ALLOW_NON_LOOPBACK_BIND"), "true"),
	}
	if c.APIToken == "" {
		return c, nil, errors.New("ORCH_API_TOKEN is required")
	}
	if c.WorkerCount < 1 || c.WorkerCount > 64 {
		return c, nil, errors.New("ORCH_WORKERS must be between 1 and 64")
	}
	if c.PollMillis < minPollMillis || c.PollMillis > maxPollMillis {
		return c, nil, fmt.Errorf("ORCH_POLL_MILLIS must be between %d and %d", minPollMillis, maxPollMillis)
	}
	if err := validateListenAddress(c.ListenAddr, c.AllowNonLoopbackBind); err != nil {
		return c, nil, err
	}

	b, err := os.ReadFile(c.RegistryPath)
	if err != nil {
		return c, nil, err
	}
	var file model.RegistryFile
	dec := json.NewDecoder(strings.NewReader(string(b)))
	dec.DisallowUnknownFields()
	if err := dec.Decode(&file); err != nil {
		return c, nil, err
	}
	registry := make(map[string]model.SkillConfig, len(file.Skills))
	for _, s := range file.Skills {
		key := s.SkillID + "@" + s.SkillVersion
		if s.SkillID == "" || s.SkillVersion == "" {
			return c, nil, errors.New("registry entries require skill_id and skill_version")
		}
		switch s.Status {
		case "draft", "approved", "deprecated", "retired", "unavailable":
		default:
			return c, nil, errors.New("invalid registry status for " + key)
		}
		switch s.CapabilityStatus {
		case "not_assessed", "partially_evaluated", "evaluated_for_profiles", "unavailable":
		default:
			return c, nil, errors.New("invalid capability_status for " + key)
		}
		switch s.PrimaryArchetype {
		case "Design / Specification", "Construction / Implementation", "Audit / Evaluation", "Orchestration / Workflow", "Diagnostic / Troubleshooting", "Transformation / Migration", "Advisory / Research":
		default:
			return c, nil, errors.New("invalid primary_archetype for " + key)
		}
		if _, exists := registry[key]; exists {
			return c, nil, errors.New("duplicate registry entry: " + key)
		}
		registry[key] = s
	}
	c.RoleRegistry, err = roleregistry.LoadRoleRegistry(c.RoleRegistryPath, c.RolesRoot)
	if err != nil {
		return c, nil, fmt.Errorf("load role registry: %w", err)
	}
	return c, registry, nil
}

func env(key, fallback string) string {
	if value := os.Getenv(key); value != "" {
		return value
	}
	return fallback
}

func envInt(key string, fallback int) (int, error) {
	value := os.Getenv(key)
	if value == "" {
		return fallback, nil
	}
	parsed, err := strconv.Atoi(strings.TrimSpace(value))
	if err != nil {
		return 0, fmt.Errorf("%s must be an integer: %w", key, err)
	}
	return parsed, nil
}

func validateListenAddress(address string, allowNonLoopback bool) error {
	host, _, err := net.SplitHostPort(address)
	if err != nil {
		return fmt.Errorf("ORCH_LISTEN_ADDR must be host:port: %w", err)
	}
	if host == "localhost" {
		return nil
	}
	ip := net.ParseIP(host)
	if ip != nil && ip.IsLoopback() {
		return nil
	}
	if !allowNonLoopback {
		return errors.New("non-loopback ORCH_LISTEN_ADDR requires explicit ORCH_ALLOW_NON_LOOPBACK_BIND=true")
	}
	return nil
}
