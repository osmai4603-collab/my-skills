package api

import (
	"crypto/subtle"
	"encoding/json"
	"errors"
	"io"
	"net/http"
	"strings"
	"time"

	"github.com/software-construction/orchestrator-runtime/internal/engine"
	"github.com/software-construction/orchestrator-runtime/internal/model"
)

type Server struct {
	Engine *engine.Engine
	token  string
	mux    *http.ServeMux
}

func New(e *engine.Engine, token string) *Server {
	s := &Server{Engine: e, token: token, mux: http.NewServeMux()}
	s.routes()
	return s
}
func (s *Server) Handler() http.Handler { return s.mux }
func (s *Server) routes() {
	s.mux.HandleFunc("GET /healthz", func(w http.ResponseWriter, r *http.Request) { writeJSON(w, 200, map[string]string{"status": "ok"}) })
	s.mux.HandleFunc("GET /readyz", func(w http.ResponseWriter, r *http.Request) {
		if err := s.Engine.Health(); err != nil {
			writeError(w, http.StatusServiceUnavailable, "runtime not ready: durable state store fault")
			return
		}
		writeJSON(w, http.StatusOK, map[string]string{"status": "ready"})
	})
	s.mux.Handle("/v1/", s.auth(http.HandlerFunc(s.handleV1)))
}
func (s *Server) auth(next http.Handler) http.Handler {
	return http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		parts := strings.Fields(r.Header.Get("Authorization"))
		got := ""
		if len(parts) == 2 && strings.EqualFold(parts[0], "Bearer") {
			got = parts[1]
		}
		if got == "" || subtle.ConstantTimeCompare([]byte(got), []byte(s.token)) != 1 {
			writeError(w, 401, "unauthorized")
			return
		}
		next.ServeHTTP(w, r)
	})
}
func (s *Server) handleV1(w http.ResponseWriter, r *http.Request) {
	path := strings.Trim(r.URL.Path, "/")
	if path == "v1/runs" && r.Method == http.MethodPost {
		s.createRun(w, r)
		return
	}
	if path == "v1/runs" && r.Method == http.MethodGet {
		runs := s.Engine.ListRuns()
		responses := make([]model.WorkflowRunResponse, 0, len(runs))
		for _, run := range runs {
			responses = append(responses, model.ToWorkflowRunResponse(run))
		}
		writeJSON(w, 200, map[string]any{"runs": responses})
		return
	}
	parts := strings.Split(path, "/")
	if len(parts) >= 3 && parts[0] == "v1" && parts[1] == "runs" {
		id := parts[2]
		if len(parts) == 3 && r.Method == http.MethodGet {
			run, ok := s.Engine.GetRun(id)
			if !ok {
				writeError(w, 404, "workflow run not found")
				return
			}
			writeJSON(w, 200, model.ToWorkflowRunResponse(run))
			return
		}
		if len(parts) == 4 && parts[3] == "events" && r.Method == http.MethodGet {
			if _, ok := s.Engine.GetRun(id); !ok {
				writeError(w, 404, "workflow run not found")
				return
			}
			writeJSON(w, 200, map[string]any{"events": s.Engine.Events(id)})
			return
		}
		if len(parts) == 4 && parts[3] == "cancel" && r.Method == http.MethodPost {
			var body struct {
				Reason string `json:"reason"`
			}
			if err := decodeJSON(r, &body); err != nil {
				writeError(w, http.StatusBadRequest, "invalid cancellation request: "+err.Error())
				return
			}
			if body.Reason == "" {
				body.Reason = "Cancellation requested"
			}
			run, err := s.Engine.CancelRun(id, body.Reason)
			if err != nil {
				writeError(w, 409, err.Error())
				return
			}
			writeJSON(w, 200, model.ToWorkflowRunResponse(run))
			return
		}
	}
	writeError(w, 404, "route not found")
}
func (s *Server) createRun(w http.ResponseWriter, r *http.Request) {
	var req model.CreateRunRequest
	if err := decodeJSON(r, &req); err != nil {
		writeError(w, 400, "invalid request: "+err.Error())
		return
	}
	run, err := s.Engine.CreateRun(req)
	if err != nil {
		writeError(w, 422, err.Error())
		return
	}
	status := 202
	if req.Plan.ExecutionMode == "plan_only" {
		status = 201
	}
	writeJSON(w, status, model.ToWorkflowRunResponse(run))
}
func decodeJSON(r *http.Request, v any) error {
	defer r.Body.Close()
	data, err := io.ReadAll(io.LimitReader(r.Body, 8*1024*1024+1))
	if err != nil {
		return err
	}
	if len(data) > 8*1024*1024 {
		return http.ErrBodyReadAfterClose
	}
	dec := json.NewDecoder(strings.NewReader(string(data)))
	dec.DisallowUnknownFields()
	if err := dec.Decode(v); err != nil {
		return err
	}
	var extra any
	if err := dec.Decode(&extra); err != io.EOF {
		return errors.New("request must contain one JSON value")
	}
	return nil
}
func writeJSON(w http.ResponseWriter, status int, v any) {
	w.Header().Set("Content-Type", "application/json")
	w.WriteHeader(status)
	_ = json.NewEncoder(w).Encode(v)
}
func writeError(w http.ResponseWriter, status int, msg string) {
	writeJSON(w, status, map[string]string{"error": msg, "timestamp": time.Now().UTC().Format(time.RFC3339Nano)})
}
