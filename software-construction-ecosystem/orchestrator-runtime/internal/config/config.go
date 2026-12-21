package config

import (
	"encoding/json"
	"errors"
	"os"
	"strconv"
	"strings"

	"github.com/software-construction/orchestrator-runtime/internal/model"
)

type Config struct {
	ListenAddr             string
	DataDir                string
	RegistryPath           string
	APIToken               string
	WorkerCount            int
	PollMillis             int
	AllowInsecureLocalHTTP bool
}

func Load() (Config, map[string]model.SkillConfig, error) {
	c := Config{
		ListenAddr:             env("ORCH_LISTEN_ADDR", ":8090"),
		DataDir:                env("ORCH_DATA_DIR", "./var"),
		RegistryPath:           env("ORCH_REGISTRY_PATH", "./config/skill-registry.json"),
		APIToken:               os.Getenv("ORCH_API_TOKEN"),
		WorkerCount:            envInt("ORCH_WORKERS", 4),
		PollMillis:             envInt("ORCH_POLL_MILLIS", 300),
		AllowInsecureLocalHTTP: strings.EqualFold(os.Getenv("ORCH_ALLOW_INSECURE_LOCAL_HTTP"), "true"),
	}
	if c.APIToken == "" {
		return c, nil, errors.New("ORCH_API_TOKEN is required")
	}
	if c.WorkerCount < 1 || c.WorkerCount > 64 {
		return c, nil, errors.New("ORCH_WORKERS must be between 1 and 64")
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
	return c, registry, nil
}

func env(k, fallback string) string {
	if v := os.Getenv(k); v != "" {
		return v
	}
	return fallback
}
func envInt(k string, fallback int) int {
	v := os.Getenv(k)
	if v == "" {
		return fallback
	}
	n, err := strconv.Atoi(v)
	if err != nil {
		return fallback
	}
	return n
}
