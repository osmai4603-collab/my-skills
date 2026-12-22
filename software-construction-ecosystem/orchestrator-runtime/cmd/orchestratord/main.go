package main

import (
	"context"
	"errors"
	"log/slog"
	"net/http"
	"os"
	"os/signal"
	"syscall"
	"time"

	"github.com/software-construction/orchestrator-runtime/internal/api"
	"github.com/software-construction/orchestrator-runtime/internal/config"
	"github.com/software-construction/orchestrator-runtime/internal/engine"
	"github.com/software-construction/orchestrator-runtime/internal/store"
)

func main() {
	cfg, registry, err := config.Load()
	if err != nil {
		slog.Error("configuration failed", "error", err)
		os.Exit(2)
	}
	journal, err := store.Open(cfg.DataDir)
	if err != nil {
		slog.Error("event journal open failed", "error", err)
		os.Exit(2)
	}
	defer journal.Close()
	eng := engine.NewWithRoleRegistry(journal, registry, cfg.RoleRegistry, cfg.WorkerCount, time.Duration(cfg.PollMillis)*time.Millisecond, cfg.AllowInsecureLocalHTTP)
	ctx, cancel := signal.NotifyContext(context.Background(), os.Interrupt, syscall.SIGTERM)
	defer cancel()
	eng.Start(ctx)
	srv := &http.Server{Addr: cfg.ListenAddr, Handler: api.New(eng, cfg.APIToken).Handler(), ReadHeaderTimeout: 5 * time.Second, ReadTimeout: 15 * time.Second, WriteTimeout: 20 * time.Second, IdleTimeout: 60 * time.Second, MaxHeaderBytes: 1 << 20}
	go func() {
		<-ctx.Done()
		shutdown, c := context.WithTimeout(context.Background(), 10*time.Second)
		defer c()
		_ = srv.Shutdown(shutdown)
	}()
	slog.Info("orchestrator runtime starting", "listen", cfg.ListenAddr, "workers", cfg.WorkerCount, "registry_entries", len(registry), "role_registry_entries", len(cfg.RoleRegistry.Entries), "data_dir", cfg.DataDir)
	if err := srv.ListenAndServe(); err != nil && !errors.Is(err, http.ErrServerClosed) {
		slog.Error("server failed", "error", err)
		os.Exit(1)
	}
	slog.Info("orchestrator runtime stopped")
}
