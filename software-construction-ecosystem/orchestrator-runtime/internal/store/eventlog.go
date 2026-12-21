package store

import (
	"bufio"
	"bytes"
	"encoding/json"
	"errors"
	"os"
	"path/filepath"
	"sort"
	"sync"

	"github.com/software-construction/orchestrator-runtime/internal/model"
)

// EventLog is a single-process, append-only journal. Every state transition is
// fsynced before becoming visible in the in-memory projection.
type EventLog struct {
	mu       sync.RWMutex
	file     *os.File
	lock     *os.File
	lockPath string
	seq      uint64
	runs     map[string]*model.Run
	events   []model.Event
}

func Open(dir string) (*EventLog, error) {
	if err := os.MkdirAll(dir, 0o700); err != nil {
		return nil, err
	}
	lock, lockPath, err := acquireRuntimeLock(dir)
	if err != nil {
		return nil, err
	}
	path := filepath.Join(dir, "orchestrator-events.jsonl")
	f, err := os.OpenFile(path, os.O_CREATE|os.O_RDWR, 0o600)
	if err != nil {
		_ = releaseRuntimeLock(lock, lockPath)
		return nil, err
	}
	st, err := f.Stat()
	if err != nil {
		f.Close()
		releaseRuntimeLock(lock, lockPath)
		return nil, err
	}
	data := make([]byte, st.Size())
	if _, err := f.ReadAt(data, 0); err != nil && !errors.Is(err, os.ErrNotExist) {
		f.Close()
		releaseRuntimeLock(lock, lockPath)
		return nil, err
	}
	// A crash can leave an incomplete final JSONL record. Keep only complete lines.
	if len(data) > 0 && data[len(data)-1] != '\n' {
		cut := -1
		for i := len(data) - 1; i >= 0; i-- {
			if data[i] == '\n' {
				cut = i + 1
				break
			}
		}
		if cut < 0 {
			data = nil
		} else {
			data = data[:cut]
		}
		if err := f.Truncate(int64(len(data))); err != nil {
			f.Close()
			releaseRuntimeLock(lock, lockPath)
			return nil, err
		}
	}
	l := &EventLog{file: f, lock: lock, lockPath: lockPath, runs: map[string]*model.Run{}}
	scanner := bufio.NewScanner(bytes.NewReader(data))
	scanner.Buffer(make([]byte, 64*1024), 64*1024*1024)
	for scanner.Scan() {
		var ev model.Event
		if err := json.Unmarshal(scanner.Bytes(), &ev); err != nil {
			f.Close()
			releaseRuntimeLock(lock, lockPath)
			return nil, errors.New("event journal contains invalid complete record: " + err.Error())
		}
		if ev.Sequence <= l.seq {
			f.Close()
			releaseRuntimeLock(lock, lockPath)
			return nil, errors.New("event journal sequence is not strictly increasing")
		}
		l.seq = ev.Sequence
		storedSnapshot := ev.Snapshot
		ev.Snapshot = nil
		l.events = append(l.events, ev)
		if storedSnapshot != nil {
			l.runs[ev.RunID] = storedSnapshot
		}
	}
	if err := scanner.Err(); err != nil {
		f.Close()
		releaseRuntimeLock(lock, lockPath)
		return nil, err
	}
	if _, err := f.Seek(0, 2); err != nil {
		f.Close()
		releaseRuntimeLock(lock, lockPath)
		return nil, err
	}
	return l, nil
}

func cloneRun(in *model.Run) (*model.Run, error) {
	b, err := json.Marshal(in)
	if err != nil {
		return nil, err
	}
	var out model.Run
	if err = json.Unmarshal(b, &out); err != nil {
		return nil, err
	}
	return &out, nil
}

func (l *EventLog) Append(ev model.Event, snapshot *model.Run) error {
	l.mu.Lock()
	defer l.mu.Unlock()
	ev.Sequence = l.seq + 1
	ev.Snapshot = nil
	if snapshot != nil {
		c, err := cloneRun(snapshot)
		if err != nil {
			return err
		}
		ev.Snapshot = c
	}
	b, err := json.Marshal(ev)
	if err != nil {
		return err
	}
	if _, err = l.file.Write(append(b, '\n')); err != nil {
		return err
	}
	if err = l.file.Sync(); err != nil {
		return err
	}
	l.seq = ev.Sequence
	storedSnapshot := ev.Snapshot
	ev.Snapshot = nil
	l.events = append(l.events, ev)
	if storedSnapshot != nil {
		l.runs[ev.RunID] = storedSnapshot
	}
	return nil
}

func (l *EventLog) GetRun(id string) (*model.Run, bool) {
	l.mu.RLock()
	defer l.mu.RUnlock()
	r, ok := l.runs[id]
	if !ok {
		return nil, false
	}
	c, err := cloneRun(r)
	if err != nil {
		return nil, false
	}
	return c, true
}
func (l *EventLog) ListRuns() []*model.Run {
	l.mu.RLock()
	defer l.mu.RUnlock()
	ids := make([]string, 0, len(l.runs))
	for id := range l.runs {
		ids = append(ids, id)
	}
	sort.Strings(ids)
	out := make([]*model.Run, 0, len(ids))
	for _, id := range ids {
		if c, err := cloneRun(l.runs[id]); err == nil {
			out = append(out, c)
		}
	}
	return out
}
func (l *EventLog) Events(runID string) []model.Event {
	l.mu.RLock()
	defer l.mu.RUnlock()
	out := make([]model.Event, 0)
	for _, e := range l.events {
		if runID == "" || e.RunID == runID {
			e.Snapshot = nil
			out = append(out, e)
		}
	}
	return out
}
func (l *EventLog) Close() error {
	l.mu.Lock()
	defer l.mu.Unlock()
	err := l.file.Close()
	if l.lock != nil {
		if e := releaseRuntimeLock(l.lock, l.lockPath); err == nil {
			err = e
		}
	}
	return err
}
