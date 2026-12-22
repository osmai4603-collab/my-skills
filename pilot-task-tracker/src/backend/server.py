"""HTTP server and REST handlers for TaskFlow Pilot."""

from __future__ import annotations

import json
import logging
import os
import re
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any

from repository import TaskRepository
from security import verify_bearer_token

FRONTEND_DIR = Path(__file__).resolve().parents[1] / "frontend"
TASK_ITEM_RE = re.compile(r"^/api/v1/tasks/([0-9]+)$")

logging.basicConfig(level=logging.INFO, format='{"ts":"%(asctime)s","level":"%(levelname)s","msg":%(message)s}')
LOGGER = logging.getLogger("taskflow")


class AppState:
    def __init__(self, repo: TaskRepository, api_token: str) -> None:
        self.repo = repo
        self.api_token = api_token
        self.metrics = {"requests_total": 0, "auth_failures_total": 0, "errors_total": 0}


def create_handler(state: AppState) -> type[BaseHTTPRequestHandler]:
    class TaskFlowHandler(BaseHTTPRequestHandler):
        def log_message(self, format: str, *args: Any) -> None:
            LOGGER.info(json.dumps({"method": self.command, "path": self.path, "client": self.client_address[0]}))

        def _send_json(self, status: int, payload: Any) -> None:
            body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.send_header("X-Content-Type-Options", "nosniff")
            self.end_headers()
            self.wfile.write(body)

        def _send_static(self, file_path: Path, content_type: str) -> None:
            if not file_path.is_file():
                self._send_json(HTTPStatus.NOT_FOUND, {"error": "not_found"})
                return
            data = file_path.read_bytes()
            self.send_response(HTTPStatus.OK)
            self.send_header("Content-Type", content_type)
            self.send_header("Content-Length", str(len(data)))
            self.send_header("X-Content-Type-Options", "nosniff")
            self.end_headers()
            self.wfile.write(data)

        def _read_json_body(self) -> dict:
            length = int(self.headers.get("Content-Length", "0"))
            if length <= 0 or length > 65536:
                raise ValueError("invalid content length")
            raw = self.rfile.read(length)
            parsed = json.loads(raw.decode("utf-8"))
            if not isinstance(parsed, dict):
                raise ValueError("JSON body must be an object")
            return parsed

        def _require_auth(self) -> bool:
            if not verify_bearer_token(self.headers.get("Authorization"), state.api_token):
                state.metrics["auth_failures_total"] += 1
                self._send_json(HTTPStatus.UNAUTHORIZED, {"error": "unauthorized"})
                return False
            return True

        def do_GET(self) -> None:
            state.metrics["requests_total"] += 1
            if self.path == "/healthz":
                ok = state.repo.health_check()
                self._send_json(HTTPStatus.OK if ok else HTTPStatus.SERVICE_UNAVAILABLE, {"status": "ok" if ok else "degraded"})
                return
            if self.path == "/metrics":
                self._send_json(HTTPStatus.OK, state.metrics)
                return
            if self.path == "/" or self.path == "/index.html":
                self._send_static(FRONTEND_DIR / "index.html", "text/html; charset=utf-8")
                return
            if self.path == "/styles.css":
                self._send_static(FRONTEND_DIR / "styles.css", "text/css; charset=utf-8")
                return
            if self.path == "/app.js":
                self._send_static(FRONTEND_DIR / "app.js", "application/javascript; charset=utf-8")
                return
            if self.path == "/api/v1/tasks":
                if not self._require_auth():
                    return
                self._send_json(HTTPStatus.OK, {"tasks": state.repo.list_tasks()})
                return
            self._send_json(HTTPStatus.NOT_FOUND, {"error": "not_found"})

        def do_POST(self) -> None:
            state.metrics["requests_total"] += 1
            if self.path != "/api/v1/tasks":
                self._send_json(HTTPStatus.NOT_FOUND, {"error": "not_found"})
                return
            if not self._require_auth():
                return
            try:
                body = self._read_json_body()
                title = body.get("title")
                status = body.get("status", "todo")
                if not isinstance(title, str) or not isinstance(status, str):
                    raise ValueError("title and status must be strings")
                task = state.repo.create_task(title=title, status=status)
                self._send_json(HTTPStatus.CREATED, {"task": task})
            except (ValueError, json.JSONDecodeError) as exc:
                state.metrics["errors_total"] += 1
                self._send_json(HTTPStatus.BAD_REQUEST, {"error": str(exc)})

        def do_PATCH(self) -> None:
            state.metrics["requests_total"] += 1
            match = TASK_ITEM_RE.match(self.path)
            if not match:
                self._send_json(HTTPStatus.NOT_FOUND, {"error": "not_found"})
                return
            if not self._require_auth():
                return
            try:
                body = self._read_json_body()
                title = body.get("title")
                status = body.get("status")
                if title is not None and not isinstance(title, str):
                    raise ValueError("title must be string")
                if status is not None and not isinstance(status, str):
                    raise ValueError("status must be string")
                updated = state.repo.update_task(int(match.group(1)), title=title, status=status)
                if updated is None:
                    self._send_json(HTTPStatus.NOT_FOUND, {"error": "task_not_found"})
                    return
                self._send_json(HTTPStatus.OK, {"task": updated})
            except (ValueError, json.JSONDecodeError) as exc:
                state.metrics["errors_total"] += 1
                self._send_json(HTTPStatus.BAD_REQUEST, {"error": str(exc)})

        def do_DELETE(self) -> None:
            state.metrics["requests_total"] += 1
            match = TASK_ITEM_RE.match(self.path)
            if not match:
                self._send_json(HTTPStatus.NOT_FOUND, {"error": "not_found"})
                return
            if not self._require_auth():
                return
            deleted = state.repo.delete_task(int(match.group(1)))
            if not deleted:
                self._send_json(HTTPStatus.NOT_FOUND, {"error": "task_not_found"})
                return
            self.send_response(HTTPStatus.NO_CONTENT)
            self.end_headers()

    return TaskFlowHandler


def run_server() -> None:
    db_path = os.environ.get("TASKFLOW_DB_PATH", "/tmp/taskflow_pilot.db")
    token = os.environ.get("TASKFLOW_API_TOKEN", "pilot-dev-token")
    port = int(os.environ.get("TASKFLOW_PORT", "8099"))
    repo = TaskRepository(db_path)
    state = AppState(repo=repo, api_token=token)
    server = ThreadingHTTPServer(("127.0.0.1", port), create_handler(state))
    LOGGER.info(json.dumps({"event": "listening", "port": port}))
    server.serve_forever()


if __name__ == "__main__":
    run_server()
