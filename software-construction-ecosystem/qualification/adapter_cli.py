#!/usr/bin/env python3
"""Fail-closed local CLI boundary for qualification adapter requests."""

from __future__ import annotations

import argparse
import fcntl
import hashlib
import json
import os
import re
import stat
import sys
import tempfile
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
PROTOCOL_VERSION = "1.0.0"
MAX_REQUEST_BYTES = 1024 * 1024
SAFE_ID = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._:-]{0,127}$")
SEMVER = re.compile(r"^[0-9]+\.[0-9]+\.[0-9]+(?:-[0-9A-Za-z.-]+)?$")
SHA256 = re.compile(r"^[a-f0-9]{64}$")
SECRET_KEY = re.compile(r"(?:token|secret|password|credential|private.?key|api.?key)", re.I)
SECRET_VALUE = re.compile(
    r"(?i)(bearer\s+[A-Za-z0-9._~+/-]+=*|-----BEGIN [A-Z ]*PRIVATE KEY-----|"
    r"(?:password|passwd|secret|token|api[_-]?key)\s*[:=]\s*[^\s,;]+|"
    r"(?:postgres|mysql|mongodb)://[^:\s]+:[^@\s]+@)"
)
REQUIRED_FIELDS = {
    "contract_version",
    "workflow_run_id",
    "work_package_id",
    "attempt_generation",
    "skill_id",
    "skill_version",
    "timeout_seconds",
    "input_fixture_sha256",
    "write_scope",
}


class RequestError(ValueError):
    """Raised when a request violates the local adapter contract."""


def canonical_json(value: Any) -> bytes:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def redact(value: Any) -> Any:
    if isinstance(value, dict):
        return {
            key: "[REDACTED]" if SECRET_KEY.search(key) else redact(item)
            for key, item in value.items()
        }
    if isinstance(value, list):
        return [redact(item) for item in value]
    if isinstance(value, str):
        return SECRET_VALUE.sub("[REDACTED]", value)
    return value


def _safe_scope(root: Path, raw_scope: Any) -> Path:
    if not isinstance(raw_scope, list) or len(raw_scope) != 1 or not isinstance(raw_scope[0], str):
        raise RequestError("write_scope must contain exactly one qualification run directory")

    relative = Path(raw_scope[0])
    if relative.is_absolute() or ".." in relative.parts or relative.parts[:2] != ("qualification", "runs"):
        raise RequestError("write_scope must be inside qualification/runs/<run-id>")
    if len(relative.parts) != 3 or not SAFE_ID.fullmatch(relative.parts[2]):
        raise RequestError("write_scope must name one safe qualification run directory")

    resolved_root = root.resolve()
    scope = root.joinpath(relative)
    current = resolved_root
    for part in relative.parts:
        current = current / part
        if current.is_symlink():
            raise RequestError("write_scope cannot contain symlinks")
    resolved_scope = scope.resolve()
    try:
        resolved_scope.relative_to((resolved_root / "qualification" / "runs").resolve())
    except ValueError as exc:
        raise RequestError("write_scope escapes the qualification run root") from exc
    return resolved_scope


def validate_request(request: Any, root: Path = ROOT) -> tuple[Path, str, str]:
    if not isinstance(request, dict):
        raise RequestError("request must be a JSON object")
    missing = REQUIRED_FIELDS - request.keys()
    extra = request.keys() - REQUIRED_FIELDS
    if missing:
        raise RequestError(f"missing request fields: {', '.join(sorted(missing))}")
    if extra:
        raise RequestError(f"unsupported request fields: {', '.join(sorted(extra))}")
    if request["contract_version"] != PROTOCOL_VERSION:
        raise RequestError("unsupported contract_version")
    for field in ("workflow_run_id", "work_package_id", "skill_id"):
        if not isinstance(request[field], str) or not SAFE_ID.fullmatch(request[field]):
            raise RequestError(f"{field} must be a safe identifier")
    if not isinstance(request["skill_version"], str) or not SEMVER.fullmatch(request["skill_version"]):
        raise RequestError("skill_version must be semantic version X.Y.Z")
    attempt = request["attempt_generation"]
    if isinstance(attempt, bool) or not isinstance(attempt, int) or attempt < 0:
        raise RequestError("attempt_generation must be a non-negative integer")
    timeout = request["timeout_seconds"]
    if isinstance(timeout, bool) or not isinstance(timeout, int) or not 1 <= timeout <= 3600:
        raise RequestError("timeout_seconds must be in [1, 3600]")
    if not isinstance(request["input_fixture_sha256"], str) or not SHA256.fullmatch(request["input_fixture_sha256"]):
        raise RequestError("input_fixture_sha256 must be a lowercase SHA-256 digest")

    scope = _safe_scope(root, request["write_scope"])
    expected_scope = Path("qualification") / "runs" / request["workflow_run_id"]
    if Path(request["write_scope"][0]) != expected_scope:
        raise RequestError("write_scope must be limited to this workflow run")
    request_hash = sha256(canonical_json(request))
    idempotency_key = sha256(canonical_json([
        request["workflow_run_id"],
        request["work_package_id"],
        request["attempt_generation"],
        request["skill_version"],
    ]))
    return scope, request_hash, idempotency_key


def _read_ledger(path: Path) -> dict[str, Any]:
    if path.is_symlink():
        raise RequestError("adapter idempotency ledger cannot be a symlink")
    if not path.exists():
        return {}
    if not path.is_file() or path.stat().st_size > 10 * 1024 * 1024:
        raise RequestError("adapter idempotency ledger is unsafe or too large")
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise RequestError("adapter idempotency ledger is unreadable") from exc
    if not isinstance(value, dict):
        raise RequestError("adapter idempotency ledger has invalid format")
    return value


def _write_ledger(path: Path, ledger: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temp_name = tempfile.mkstemp(prefix=".adapter-ledger-", dir=path.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as stream:
            json.dump(ledger, stream, ensure_ascii=False, sort_keys=True)
            stream.write("\n")
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temp_name, path)
    finally:
        if os.path.exists(temp_name):
            os.unlink(temp_name)


def execute_request(request: Any, root: Path = ROOT) -> dict[str, Any]:
    scope, request_hash, key = validate_request(request, root)
    scope.mkdir(parents=True, exist_ok=True)
    ledger_path = scope / ".adapter-idempotency.json"
    lock_path = scope / ".adapter-idempotency.lock"
    if lock_path.is_symlink():
        raise RequestError("adapter idempotency lock cannot be a symlink")
    if lock_path.exists() and not lock_path.is_file():
        raise RequestError("adapter idempotency lock is not a regular file")
    lock_fd = os.open(lock_path, os.O_CREAT | os.O_RDWR | getattr(os, "O_NOFOLLOW", 0), 0o600)
    try:
        lock_stat = os.fstat(lock_fd)
        if not stat.S_ISREG(lock_stat.st_mode) or lock_stat.st_mode & 0o077:
            raise RequestError("adapter idempotency lock has unsafe file type or permissions")
        fcntl.flock(lock_fd, fcntl.LOCK_EX)
        ledger = _read_ledger(ledger_path)
        previous = ledger.get(key)
        if previous is not None:
            if not isinstance(previous, dict) or previous.get("request_sha256") != request_hash:
                raise RequestError("idempotency key was reused with different request data")
            cached = previous.get("response")
            if (
                not isinstance(cached, dict)
                or cached.get("execution_status") != "ADAPTER_FAILED"
                or cached.get("workflow_run_id") != request["workflow_run_id"]
                or cached.get("work_package_id") != request["work_package_id"]
                or cached.get("attempt_generation") != request["attempt_generation"]
            ):
                raise RequestError("adapter idempotency ledger entry is invalid")
            return cached

        response = {
            "contract_version": PROTOCOL_VERSION,
            "execution_status": "ADAPTER_FAILED",
            "workflow_run_id": request["workflow_run_id"],
            "work_package_id": request["work_package_id"],
            "attempt_generation": request["attempt_generation"],
            "raw_output_ref": None,
            "raw_output_sha256": None,
            "redactions_applied": [],
            "errors": ["No trusted execution backend is configured; request was not executed."],
        }
        ledger[key] = {"request_sha256": request_hash, "response": response}
        _write_ledger(ledger_path, ledger)
        return response
    finally:
        os.close(lock_fd)


def readiness(root: Path = ROOT, environment: dict[str, str] | None = None) -> dict[str, Any]:
    runs = root / "qualification" / "runs"
    env = os.environ if environment is None else environment
    secret_names = sorted(name for name in env if SECRET_KEY.search(name))
    workspace_ready = runs.is_dir() and not runs.is_symlink()
    execution_backend_available = False
    ready = workspace_ready and not secret_names and execution_backend_available
    return {
        "status": "READY" if ready else "BLOCKED",
        "local_runs_directory": workspace_ready,
        "network_listener": False,
        "execution_backend": "NOT_CONFIGURED",
        "execution_available": execution_backend_available,
        "secret_environment_names_present": secret_names,
        "production_credentials_allowed": False,
    }


def map_gold_envelope(envelope: Any) -> dict[str, Any]:
    if not isinstance(envelope, dict):
        raise RequestError("Gold run envelope must be a JSON object")
    for field in ("run_id", "case_id", "skill_id", "skill_version", "input_fixture_sha256"):
        if field not in envelope:
            raise RequestError(f"Gold run envelope is missing {field}")
    run_id = envelope["run_id"]
    case_id = envelope["case_id"]
    if not isinstance(run_id, str) or not SAFE_ID.fullmatch(run_id):
        raise RequestError("run_id must be a safe identifier")
    if not isinstance(case_id, str) or not SAFE_ID.fullmatch(case_id):
        raise RequestError("case_id must be a safe identifier")
    if not isinstance(envelope["skill_id"], str) or not SAFE_ID.fullmatch(envelope["skill_id"]):
        raise RequestError("skill_id must be a safe identifier")
    if not isinstance(envelope["skill_version"], str) or not SEMVER.fullmatch(envelope["skill_version"]):
        raise RequestError("skill_version must be semantic version X.Y.Z")
    fixture_sha = envelope["input_fixture_sha256"]
    if not isinstance(fixture_sha, str) or not SHA256.fullmatch(fixture_sha):
        raise RequestError("input_fixture_sha256 must be a lowercase SHA-256 digest")
    return {
        "contract_version": PROTOCOL_VERSION,
        "workflow_run_id": run_id,
        "work_package_id": case_id,
        "attempt_generation": 1,
        "skill_id": envelope["skill_id"],
        "skill_version": envelope["skill_version"],
        "timeout_seconds": 900,
        "input_fixture_sha256": fixture_sha,
        "write_scope": [f"qualification/runs/{run_id}"],
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)
    subparsers.add_parser("health", help="Report local CLI protocol health")
    subparsers.add_parser("readiness", help="Check local qualification prerequisites")
    subparsers.add_parser("run", help="Validate a JSON request and fail closed without a backend")
    subparsers.add_parser("run-envelope", help="Map a Gold run envelope and fail closed without a backend")
    args = parser.parse_args(argv)

    if args.command == "health":
        print(json.dumps({"status": "OK", "protocol_version": PROTOCOL_VERSION, "transport": "local-cli"}))
        return 0
    if args.command == "readiness":
        result = readiness()
        print(json.dumps(result, ensure_ascii=False))
        return 0 if result["status"] == "READY" else 2

    raw = sys.stdin.buffer.read(MAX_REQUEST_BYTES + 1)
    if len(raw) > MAX_REQUEST_BYTES:
        print(json.dumps({"error": "request exceeds maximum size"}), file=sys.stderr)
        return 2
    try:
        request = json.loads(raw.decode("utf-8"))
        if args.command == "run-envelope":
            request = map_gold_envelope(request)
        result = redact(execute_request(request))
    except (UnicodeDecodeError, json.JSONDecodeError, RequestError, OSError) as exc:
        print(json.dumps({"error": str(exc)}, ensure_ascii=False), file=sys.stderr)
        return 2
    print(json.dumps(result, ensure_ascii=False))
    return 3 if result["execution_status"] == "ADAPTER_FAILED" else 0


if __name__ == "__main__":
    raise SystemExit(main())
