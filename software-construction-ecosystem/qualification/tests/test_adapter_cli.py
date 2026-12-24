from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import adapter_cli as adapter


def request_for(root: Path, **overrides: object) -> dict[str, object]:
    request: dict[str, object] = {
        "contract_version": "1.0.0",
        "workflow_run_id": "run-001",
        "work_package_id": "wp-001",
        "attempt_generation": 1,
        "skill_id": "software-construction.skill.example",
        "skill_version": "1.0.0",
        "timeout_seconds": 900,
        "input_fixture_sha256": "a" * 64,
        "write_scope": ["qualification/runs/run-001"],
    }
    request.update(overrides)
    return request


class AdapterCliTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        (self.root / "qualification" / "runs").mkdir(parents=True)

    def tearDown(self) -> None:
        self.temp.cleanup()

    def test_request_is_not_executed_without_trusted_backend(self) -> None:
        result = adapter.execute_request(request_for(self.root), self.root)
        self.assertEqual(result["execution_status"], "ADAPTER_FAILED")
        self.assertIsNone(result["raw_output_ref"])
        self.assertFalse((self.root / "qualification/runs/run-001/raw-output.txt").exists())

    def test_same_idempotency_key_returns_same_failure(self) -> None:
        request = request_for(self.root)
        first = adapter.execute_request(request, self.root)
        replay = adapter.execute_request(request, self.root)
        self.assertEqual(first, replay)

    def test_changed_request_reusing_idempotency_key_is_rejected(self) -> None:
        adapter.execute_request(request_for(self.root), self.root)
        changed = request_for(self.root, input_fixture_sha256="b" * 64)
        with self.assertRaisesRegex(adapter.RequestError, "reused with different request"):
            adapter.execute_request(changed, self.root)

    def test_write_scope_rejects_traversal_and_foreign_run(self) -> None:
        for scope in (["qualification/runs/../other"], ["qualification/runs/other"]):
            with self.subTest(scope=scope), self.assertRaises(adapter.RequestError):
                adapter.validate_request(request_for(self.root, write_scope=scope), self.root)

    def test_write_scope_rejects_symlink(self) -> None:
        run = self.root / "qualification" / "runs" / "run-001"
        run.symlink_to(self.root, target_is_directory=True)
        with self.assertRaisesRegex(adapter.RequestError, "symlinks"):
            adapter.validate_request(request_for(self.root), self.root)

    def test_idempotency_ledger_rejects_symlink(self) -> None:
        run = self.root / "qualification" / "runs" / "run-001"
        run.mkdir()
        outside = self.root / "outside.json"
        outside.write_text("{}", encoding="utf-8")
        (run / ".adapter-idempotency.json").symlink_to(outside)
        with self.assertRaisesRegex(adapter.RequestError, "cannot be a symlink"):
            adapter.execute_request(request_for(self.root), self.root)
        self.assertEqual(outside.read_text(encoding="utf-8"), "{}")

    def test_secret_keys_and_values_are_redacted(self) -> None:
        token = "Bearer " + ".".join(("test", "value", "token"))
        password = "pass" + "word=" + "unit-test-value"
        value = {
            "api_token": "do-not-return",
            "message": f"Authorization: {token} and {password}",
        }
        redacted = adapter.redact(value)
        self.assertEqual(redacted["api_token"], "[REDACTED]")
        self.assertEqual(redacted["message"], "Authorization: [REDACTED] and [REDACTED]")

    def test_readiness_blocks_secret_environment_variable_names(self) -> None:
        result = adapter.readiness(self.root, {"PATH": "/bin", "SERVICE_TOKEN": "not-inspected"})
        self.assertEqual(result["status"], "BLOCKED")
        self.assertEqual(result["secret_environment_names_present"], ["SERVICE_TOKEN"])

    def test_readiness_blocks_when_no_backend_is_configured(self) -> None:
        result = adapter.readiness(self.root, {"PATH": "/bin"})
        self.assertEqual(result["status"], "BLOCKED")
        self.assertFalse(result["execution_available"])

    def test_no_subprocess_or_network_execution_occurs(self) -> None:
        with patch("subprocess.Popen", side_effect=AssertionError("subprocess must not run")), patch(
            "socket.socket", side_effect=AssertionError("network must not be used")
        ):
            result = adapter.execute_request(request_for(self.root), self.root)
        self.assertEqual(result["execution_status"], "ADAPTER_FAILED")

    def test_cli_health_reports_local_protocol(self) -> None:
        with patch("sys.argv", ["adapter_cli.py", "health"]), patch("builtins.print") as output:
            self.assertEqual(adapter.main(), 0)
        self.assertEqual(json.loads(output.call_args.args[0])["status"], "OK")

    def test_gold_envelope_maps_to_adapter_contract_and_fails_closed(self) -> None:
        envelope = {
            "run_id": "run-001",
            "case_id": "GOLD-API-001-01",
            "skill_id": "software-construction.skill.example",
            "skill_version": "1.0.0",
            "input_fixture_sha256": "a" * 64,
        }
        request = adapter.map_gold_envelope(envelope)
        self.assertEqual(request["workflow_run_id"], "run-001")
        self.assertEqual(request["work_package_id"], "GOLD-API-001-01")
        self.assertEqual(request["write_scope"], ["qualification/runs/run-001"])
        result = adapter.execute_request(request, self.root)
        self.assertEqual(result["execution_status"], "ADAPTER_FAILED")


if __name__ == "__main__":
    unittest.main()
