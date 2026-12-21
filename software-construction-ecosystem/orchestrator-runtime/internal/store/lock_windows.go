//go:build windows

package store

import (
	"fmt"
	"os"
	"path/filepath"
)

// Windows fallback uses exclusive file creation. After an unclean process crash,
// an operator must verify the PID is no longer active and remove the stale lock.
func acquireRuntimeLock(dir string) (*os.File, string, error) {
	path := filepath.Join(dir, "orchestrator-runtime.lock")
	f, err := os.OpenFile(path, os.O_CREATE|os.O_EXCL|os.O_WRONLY, 0o600)
	if err != nil {
		return nil, "", fmt.Errorf("runtime data directory is already locked or has a stale Windows lock; verify the recorded PID before removing the lock file")
	}
	_, _ = fmt.Fprintf(f, "%d\n", os.Getpid())
	_ = f.Sync()
	return f, path, nil
}

func releaseRuntimeLock(f *os.File, path string) error {
	if f == nil {
		return nil
	}
	err := f.Close()
	if removeErr := os.Remove(path); err == nil {
		err = removeErr
	}
	return err
}
