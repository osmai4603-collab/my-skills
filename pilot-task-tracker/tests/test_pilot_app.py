"""Executable unit, persistence, API contract, security, and E2E tests for TaskFlow Pilot."""

from __future__ import annotations

import json
import sys
import tempfile
import threading
import unittest
import urllib.error
import urllib.request
from http.server import ThreadingHTTPServer
from pathlib import Path

BACKEND_DIR = Path(__file__).resolve().parents[1] / "src" / "backend"
sys.path.insert(0, str(BACKEND_DIR))

from repository import TaskRepository  # noqa: E402
from security import verify_bearer_token  # noqa: E402
from server import AppState, create_handler  # noqa: E402


class TaskFlowPilotTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp_dir = tempfile.TemporaryDirectory()
        self.db_path = Path(self.tmp_dir.name) / "test.db"
        self.token = "secret-pilot-token"
        self.repo = TaskRepository(self.db_path)
        self.state = AppState(repo=self.repo, api_token=self.token)
        self.server = ThreadingHTTPServer(("127.0.0.1", 0), create_handler(self.state))
        self.port = self.server.server_address[1]
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()

    def tearDown(self) -> None:
        self.server.shutdown()
        self.server.server_close()
        self.tmp_dir.cleanup()

    def _request(self, method: str, path: str, body: dict | None = None, token: str | None = None) -> tuple[int, dict | str]:
        data = json.dumps(body).encode("utf-8") if body is not None else None
        headers = {"Content-Type": "application/json"}
        if token is not None:
            headers["Authorization"] = f"Bearer {token}"
        req = urllib.request.Request(f"http://127.0.0.1:{self.port}{path}", data=data, headers=headers, method=method)
        try:
            with urllib.request.urlopen(req) as resp:
                raw = resp.read().decode("utf-8")
                return resp.status, json.loads(raw) if raw and resp.headers.get("Content-Type", "").startswith("application/json") else raw
        except urllib.error.HTTPError as err:
            raw = err.read().decode("utf-8")
            return err.code, json.loads(raw) if raw else {}

    def test_security_bearer_verification(self) -> None:
        self.assertTrue(verify_bearer_token("Bearer secret-pilot-token", self.token))
        self.assertFalse(verify_bearer_token("Bearer wrong", self.token))
        self.assertFalse(verify_bearer_token(None, self.token))
        code, _ = self._request("GET", "/api/v1/tasks")
        self.assertEqual(code, 401)

    def test_health_metrics_and_frontend_served(self) -> None:
        code, health = self._request("GET", "/healthz")
        self.assertEqual(code, 200)
        self.assertEqual(health["status"], "ok")
        code_ui, html = self._request("GET", "/")
        self.assertEqual(code_ui, 200)
        self.assertIn("TaskFlow", html)

    def test_task_crud_lifecycle_and_validation(self) -> None:
        code, created = self._request("POST", "/api/v1/tasks", {"title": "Build pilot", "status": "todo"}, token=self.token)
        self.assertEqual(code, 201)
        task_id = created["task"]["id"]

        bad_code, _ = self._request("POST", "/api/v1/tasks", {"title": "Invalid", "status": "unknown"}, token=self.token)
        self.assertEqual(bad_code, 400)

        code_list, listed = self._request("GET", "/api/v1/tasks", token=self.token)
        self.assertEqual(code_list, 200)
        self.assertEqual(len(listed["tasks"]), 1)

        code_patch, patched = self._request("PATCH", f"/api/v1/tasks/{task_id}", {"status": "done"}, token=self.token)
        self.assertEqual(code_patch, 200)
        self.assertEqual(patched["task"]["status"], "done")

        code_del, _ = self._request("DELETE", f"/api/v1/tasks/{task_id}", token=self.token)
        self.assertEqual(code_del, 204)

        code_m, metrics = self._request("GET", "/metrics")
        self.assertEqual(code_m, 200)
        self.assertGreaterEqual(metrics["requests_total"], 5)


if __name__ == "__main__":
    unittest.main(verbosity=2)
