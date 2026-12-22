"""SQLite persistence repository and migration runner for TaskFlow."""

from __future__ import annotations

import sqlite3
from datetime import datetime, timezone
from pathlib import Path

VALID_STATUSES = ("todo", "in_progress", "done")
MIGRATIONS_DIR = Path(__file__).resolve().parent / "migrations"


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


class TaskRepository:
    """Manages SQLite task persistence with parameterized queries."""

    def __init__(self, db_path: str | Path) -> None:
        self.db_path = str(db_path)
        self.apply_migrations()

    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn

    def apply_migrations(self) -> None:
        sql_files = sorted(MIGRATIONS_DIR.glob("*.sql"))
        with self._connect() as conn:
            for sql_file in sql_files:
                conn.executescript(sql_file.read_text(encoding="utf-8"))

    def health_check(self) -> bool:
        with self._connect() as conn:
            row = conn.execute("SELECT 1 AS ok").fetchone()
            return bool(row and row["ok"] == 1)

    def list_tasks(self) -> list[dict]:
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT id, title, status, created_at, updated_at FROM tasks ORDER BY id DESC"
            ).fetchall()
            return [dict(r) for r in rows]

    def create_task(self, title: str, status: str = "todo") -> dict:
        clean_title = title.strip()
        if not (1 <= len(clean_title) <= 120):
            raise ValueError("title must be 1..120 non-whitespace characters")
        if status not in VALID_STATUSES:
            raise ValueError(f"status must be one of {VALID_STATUSES}")
        now = utc_now_iso()
        with self._connect() as conn:
            cur = conn.execute(
                "INSERT INTO tasks (title, status, created_at, updated_at) VALUES (?, ?, ?, ?)",
                (clean_title, status, now, now),
            )
            row = conn.execute(
                "SELECT id, title, status, created_at, updated_at FROM tasks WHERE id = ?",
                (cur.lastrowid,),
            ).fetchone()
            return dict(row)

    def update_task(self, task_id: int, title: str | None = None, status: str | None = None) -> dict | None:
        updates: list[str] = []
        params: list[object] = []
        if title is not None:
            clean_title = title.strip()
            if not (1 <= len(clean_title) <= 120):
                raise ValueError("title must be 1..120 non-whitespace characters")
            updates.append("title = ?")
            params.append(clean_title)
        if status is not None:
            if status not in VALID_STATUSES:
                raise ValueError(f"status must be one of {VALID_STATUSES}")
            updates.append("status = ?")
            params.append(status)
        if not updates:
            raise ValueError("at least one of title or status must be provided")

        updates.append("updated_at = ?")
        params.append(utc_now_iso())
        params.append(task_id)

        with self._connect() as conn:
            cur = conn.execute(f"UPDATE tasks SET {', '.join(updates)} WHERE id = ?", params)
            if cur.rowcount == 0:
                return None
            row = conn.execute(
                "SELECT id, title, status, created_at, updated_at FROM tasks WHERE id = ?",
                (task_id,),
            ).fetchone()
            return dict(row)

    def delete_task(self, task_id: int) -> bool:
        with self._connect() as conn:
            cur = conn.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
            return cur.rowcount > 0
