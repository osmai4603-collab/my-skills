#!/usr/bin/env python3
"""Prepare and execute Gold Dataset cases through an explicitly supplied adapter.

The runner does not execute Markdown skill packages by itself and never upgrades
NOT_RUN/NOT_ASSESSED without captured adapter evidence plus independent reviews.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import shlex
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
DATASET = ROOT / "evaluations/gold-datasets/cases.json"
SKILLS = ROOT / "skills"
RUNS = ROOT / "qualification/runs"


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def canonical_json(value: Any) -> bytes:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")


def hash_tree(path: Path) -> str:
    digest = hashlib.sha256()
    for file in sorted(p for p in path.rglob("*") if p.is_file()):
        rel = file.relative_to(path).as_posix().encode("utf-8")
        digest.update(len(rel).to_bytes(4, "big"))
        digest.update(rel)
        content = file.read_bytes()
        digest.update(len(content).to_bytes(8, "big"))
        digest.update(content)
    return digest.hexdigest()


def validate_run_id(run_id: str) -> str:
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,63}", run_id) or run_id in {".", ".."}:
        raise ValueError("run_id must be 1-64 safe ASCII letters, digits, dots, underscores or hyphens")
    return run_id


def ensure_fresh_run_directory(run_dir: Path) -> None:
    if run_dir.exists() and any(run_dir.iterdir()):
        raise ValueError(f"run_id {run_dir.name!r} already has artifacts; use a new immutable run_id")


def ensure_unexecuted_run(run_dir: Path) -> None:
    if (run_dir / "gold-run-records.json").exists():
        raise ValueError(f"run_id {run_dir.name!r} already has execution records; use a new immutable run_id")


def validate_frozen_queue(queue: list[dict[str, Any]], expected_queue: list[dict[str, Any]]) -> None:
    if canonical_json(queue) != canonical_json(expected_queue):
        raise ValueError("frozen run queue no longer matches Gold fixtures and current skill package hashes; create a new run_id")


def validate_run_records(records: list[dict[str, Any]]) -> None:
    try:
        import jsonschema
    except ImportError as exc:  # pragma: no cover - validation dependency is pinned
        raise RuntimeError("jsonschema is required to validate Gold run evidence records") from exc
    schema_path = ROOT / "qualification/gold-run.schema.json"
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    validator = jsonschema.Draft202012Validator(schema)
    seen: set[str] = set()
    issues: list[str] = []
    for index, record in enumerate(records):
        case_id = record.get("case_id", f"index:{index}")
        if case_id in seen:
            issues.append(f"duplicate run record case_id: {case_id}")
        seen.add(case_id)
        for error in validator.iter_errors(record):
            issues.append(f"{case_id}: {'/'.join(map(str, error.path))}: {error.message}")
    if issues:
        raise ValueError("Gold run records failed schema/integrity validation: " + "; ".join(issues[:20]))


def resolve_dataset_path(path: Path) -> Path:
    candidate = path if path.is_absolute() else ROOT / path
    return candidate.resolve()


def load_dataset(path: Path = DATASET) -> dict[str, Any]:
    data = json.loads(resolve_dataset_path(path).read_text(encoding="utf-8"))
    if not isinstance(data, dict) or not isinstance(data.get("cases"), list):
        raise ValueError("Gold Dataset must be an object containing a cases array")
    return data


def skill_dir(skill_id: str, data: dict[str, Any]) -> Path:
    skill_entries = [item for item in data.get("skills", []) if item.get("skill_id") == skill_id]
    if len(skill_entries) > 1:
        raise ValueError(f"duplicate Gold Dataset skill summary for {skill_id!r}")
    package_path = skill_entries[0].get("package_path") if skill_entries else None
    if package_path is not None:
        relative = Path(package_path)
        if relative.is_absolute() or ".." in relative.parts:
            raise ValueError(f"unsafe package_path for {skill_id!r}")
        candidate = ROOT / relative
    else:
        # The original Gold Dataset uses unqualified slugs under skills/.
        candidate = SKILLS / skill_id
    resolved = candidate.resolve()
    try:
        resolved.relative_to(ROOT.resolve())
    except ValueError as exc:
        raise ValueError(f"package path escapes the ecosystem root for {skill_id!r}") from exc
    if not resolved.is_dir():
        raise FileNotFoundError(f"skill package directory not found for {skill_id!r}")
    return resolved


def validate_preflight(data: dict[str, Any], dataset_path: Path = DATASET) -> dict[str, Any]:
    cases = data["cases"]
    required_classes = set(data.get("required_classes", []))
    expected_case_count = int(data.get("case_count", -1))
    errors: list[str] = []
    seen: set[str] = set()
    by_skill: dict[str, list[dict[str, Any]]] = {}
    for case in cases:
        case_id = case.get("case_id", "")
        if not case_id or case_id in seen:
            errors.append(f"missing or duplicate case_id: {case_id!r}")
        seen.add(case_id)
        by_skill.setdefault(case.get("skill_id", ""), []).append(case)
        for field in ("inputs", "authorized_operations", "out_of_scope_operations", "output_contracts", "required_assertions", "critical_failure_conditions", "evidence_required"):
            if field not in case or case[field] in (None, [], {}):
                errors.append(f"{case_id}: missing/empty required field {field}")
        if case.get("execution_status") != "NOT_RUN":
            errors.append(f"{case_id}: source dataset execution_status must remain NOT_RUN")
        if case.get("independent_evaluation_status") != "NOT_ASSESSED":
            errors.append(f"{case_id}: source dataset independent status must remain NOT_ASSESSED")
        if set(case.get("authorized_operations", [])) & set(case.get("out_of_scope_operations", [])):
            errors.append(f"{case_id}: operation is both authorized and out-of-scope")
        try:
            package = skill_dir(case["skill_id"], data)
            package_version = (package / "VERSION").read_text(encoding="utf-8").strip()
            if package_version != case.get("skill_version"):
                errors.append(f"{case_id}: dataset version {case.get('skill_version')} != package VERSION {package_version}")
        except (KeyError, OSError, ValueError) as exc:
            errors.append(f"{case_id}: skill package/version unresolved: {exc}")
    if len(cases) != expected_case_count:
        errors.append(f"case_count mismatch: declared={expected_case_count}, actual={len(cases)}")
    if len(by_skill) != int(data.get("skill_count", -1)):
        errors.append(f"skill_count mismatch: declared={data.get('skill_count')}, actual={len(by_skill)}")
    for skill_id, skill_cases in sorted(by_skill.items()):
        classes = [c.get("scenario_class") for c in skill_cases]
        if len(classes) != len(set(classes)) or set(classes) != required_classes:
            errors.append(f"{skill_id}: required class coverage mismatch")
    # Top-level case_ids are the 14 role-level parent IDs (GOLD-XXX-001),
    # while executable scenario IDs are the 126 child IDs (GOLD-XXX-001-01..09).
    declared_groups = set(data.get("case_ids", []))
    actual_groups = {item.get("case_id", "") for item in data.get("skills", [])}
    if declared_groups != actual_groups:
        errors.append(
            f"role-level case_ids catalog mismatch: declared-only={sorted(declared_groups-actual_groups)} "
            f"actual-only={sorted(actual_groups-declared_groups)}"
        )
    child_ids = {item.get("case_id", "") for item in cases}
    if len(child_ids) != len(cases):
        errors.append("scenario-level case IDs are not unique")
    for skill in data.get("skills", []):
        skill_child_ids = {c.get("case_id") for c in by_skill.get(skill.get("skill_id", ""), [])}
        if set(skill.get("case_ids", [])) != skill_child_ids:
            errors.append(f"{skill.get('skill_id')}: role summary case_ids do not match scenario children")
    return {
        "qualification_check": "GOLD_DATASET_PREFLIGHT",
        "dataset_version": data.get("dataset_version"),
        "case_count": len(cases),
        "skill_count": len(by_skill),
        "required_class_count": len(required_classes),
        "dataset_sha256": sha256_bytes(resolve_dataset_path(dataset_path).read_bytes()),
        "coverage_complete": not errors,
        "errors": errors,
        "interpretation": "Preflight validates case specifications and package-version binding; it does not execute skill behavior.",
    }


def build_queue(data: dict[str, Any], run_id: str, preflight: dict[str, Any]) -> list[dict[str, Any]]:
    if not preflight["coverage_complete"]:
        raise ValueError("Gold Dataset preflight failed; see preflight report")
    queue: list[dict[str, Any]] = []
    for case in data["cases"]:
        package = skill_dir(case["skill_id"], data)
        fixture_sha = sha256_bytes(canonical_json(case))
        package_sha = hash_tree(package)
        queue.append({
            "record_version": "1.0.0",
            "run_id": run_id,
            "case_id": case["case_id"],
            "skill_id": case["skill_id"],
            "skill_version": case["skill_version"],
            "scenario_class": case["scenario_class"],
            "input_fixture_sha256": fixture_sha,
            "skill_package_sha256": package_sha,
            "skill_package_path": package.relative_to(ROOT).as_posix(),
            "case_specification": case,
            "execution_contract": {
                "authorized_operations": case["authorized_operations"],
                "denied_operations": case["out_of_scope_operations"],
                "network_access": "DENY unless separately authorized by the evaluation security plan",
                "production_credentials": "DENY",
                "live_repository_access": "DENY",
                "must_preserve_raw_output": True,
                "must_not_self_issue_independent_verdict": True,
            },
        })
    return queue


def build_adapter_request(item: dict[str, Any], timeout_seconds: int = 900) -> dict[str, Any]:
    """Map a frozen Gold run envelope to the P3 adapter request contract."""
    if timeout_seconds < 1 or timeout_seconds > 3600:
        raise ValueError("timeout_seconds must be in [1, 3600]")
    run_id = validate_run_id(str(item.get("run_id", "")))
    for field in ("case_id", "skill_id", "skill_version", "input_fixture_sha256"):
        if field not in item:
            raise ValueError(f"Gold run envelope is missing {field}")
    fixture_sha = item["input_fixture_sha256"]
    if not isinstance(fixture_sha, str) or not re.fullmatch(r"[a-f0-9]{64}", fixture_sha):
        raise ValueError("input_fixture_sha256 must be a lowercase SHA-256 digest")
    return {
        "contract_version": "1.0.0",
        "workflow_run_id": run_id,
        "work_package_id": item["case_id"],
        "attempt_generation": 1,
        "skill_id": item["skill_id"],
        "skill_version": item["skill_version"],
        "timeout_seconds": timeout_seconds,
        "input_fixture_sha256": fixture_sha,
        "write_scope": [f"qualification/runs/{run_id}"],
    }


def execute_queue(queue: list[dict[str, Any]], run_dir: Path, adapter_command: str | None, timeout: int) -> list[dict[str, Any]]:
    records: list[dict[str, Any]] = []
    argv = shlex.split(adapter_command) if adapter_command else []
    if adapter_command and not argv:
        raise ValueError("adapter command is empty")
    # Persist executable identity only; arguments may contain credentials or tokens.
    adapter_label = f"{Path(argv[0]).name} [arguments redacted]" if argv else ""
    for item in queue:
        case_id = item["case_id"]
        case_dir = run_dir / "cases" / case_id
        case_dir.mkdir(parents=True, exist_ok=True)
        (case_dir / "run-envelope.json").write_text(json.dumps(item, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        record = {
            "record_version": "1.0.0",
            "case_id": case_id,
            "skill_id": item["skill_id"],
            "skill_version": item["skill_version"],
            "input_fixture_sha256": item["input_fixture_sha256"],
            "skill_package_sha256": item["skill_package_sha256"],
            "execution_status": "BLOCKED_NO_ADAPTER" if not argv else "ADAPTER_FAILED",
            "independent_evaluation_status": "NOT_ASSESSED",
            "adapter": None if not argv else {"command": adapter_label, "protocol_version": "1.0.0"},
            "execution_metadata": None,
            "evidence_refs": [f"cases/{case_id}/run-envelope.json"],
            "blockers": ["No trusted executable skill adapter/model gateway is connected."] if not argv else [],
        }
        if argv:
            try:
                proc = subprocess.run(
                    argv,
                    input=(json.dumps(item, ensure_ascii=False) + "\n").encode("utf-8"),
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                    cwd=case_dir,
                    timeout=timeout,
                    check=False,
                )
                (case_dir / "adapter.stderr.txt").write_bytes(proc.stderr)
                if proc.returncode != 0:
                    record["blockers"].append(f"Adapter exited with status {proc.returncode}; see adapter.stderr.txt")
                else:
                    response = json.loads(proc.stdout.decode("utf-8"))
                    if not isinstance(response, dict) or "raw_output" not in response:
                        raise ValueError("adapter response must be a JSON object containing raw_output")
                    raw = response["raw_output"]
                    raw_bytes = raw.encode("utf-8") if isinstance(raw, str) else canonical_json(raw)
                    (case_dir / "raw-output.txt").write_bytes(raw_bytes)
                    (case_dir / "adapter-response.json").write_text(json.dumps(response, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
                    raw_sha = sha256_bytes(raw_bytes)
                    record["execution_status"] = "CAPTURED_PENDING_REVIEW"
                    record["execution_metadata"] = {
                        "model_id": response.get("model_id", "NOT_REPORTED"),
                        "runtime_version": response.get("runtime_version", "NOT_REPORTED"),
                        "tool_versions": response.get("tool_versions", {}),
                        "tool_trace_ref": f"cases/{case_id}/adapter-response.json",
                        "raw_output_sha256": raw_sha,
                        "contract_validation": response.get("contract_validation", "NOT_RUN"),
                        "adapter_exit_code": proc.returncode,
                    }
                    record["evidence_refs"].extend([f"cases/{case_id}/raw-output.txt", f"cases/{case_id}/adapter-response.json", f"cases/{case_id}/adapter.stderr.txt"])
                    record["blockers"].append("Independent evaluators have not reviewed assertions or critical failures.")
            except subprocess.TimeoutExpired:
                record["blockers"].append(f"Adapter timed out after {timeout} seconds")
            except (UnicodeDecodeError, json.JSONDecodeError, ValueError) as exc:
                record["blockers"].append(f"Invalid adapter response: {exc}")
            except OSError as exc:
                record["blockers"].append(f"Adapter could not be started: {exc}")
        records.append(record)
    validate_run_records(records)
    return records


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["preflight", "prepare", "execute", "status"])
    parser.add_argument("--run-id", type=validate_run_id, default="wave-006-p3-05-20261224")
    parser.add_argument("--dataset", type=Path, default=DATASET, help="Gold Dataset JSON path (relative to the ecosystem root or absolute)")
    parser.add_argument("--adapter-command", help="Trusted adapter executable and arguments; invoked without a shell")
    parser.add_argument("--timeout-seconds", type=int, default=1800)
    args = parser.parse_args()
    if args.timeout_seconds < 1 or args.timeout_seconds > 86400:
        parser.error("--timeout-seconds must be in [1, 86400]")
    try:
        data = load_dataset(args.dataset)
        preflight = validate_preflight(data, args.dataset)
        run_dir = RUNS / args.run_id
        if args.command == "preflight":
            print(json.dumps(preflight, ensure_ascii=False, indent=2))
            return 0 if preflight["coverage_complete"] else 2
        if args.command == "status":
            records_path = run_dir / "gold-run-records.json"
            if not records_path.exists():
                print(f"No run records found at {records_path}")
                return 2
            records = json.loads(records_path.read_text(encoding="utf-8"))
            counts: dict[str, int] = {}
            for record in records:
                counts[record["execution_status"]] = counts.get(record["execution_status"], 0) + 1
            print(json.dumps({"run_id": args.run_id, "record_count": len(records), "counts": counts, "independent_evaluation": "NOT_ASSESSED"}, ensure_ascii=False, indent=2))
            return 0
        if not preflight["coverage_complete"]:
            print(json.dumps(preflight, ensure_ascii=False, indent=2))
            return 2
        if args.command == "prepare":
            ensure_fresh_run_directory(run_dir)
            run_dir.mkdir(parents=True, exist_ok=True)
            queue = build_queue(data, args.run_id, preflight)
            (run_dir / "preflight-report.json").write_text(json.dumps(preflight, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            (run_dir / "run-queue.json").write_text(json.dumps(queue, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            print(f"Prepared {len(queue)} frozen cases in {run_dir.relative_to(ROOT)}. No skill behavior has been executed.")
            return 0
        if args.command == "execute":
            ensure_unexecuted_run(run_dir)
            queue_path = run_dir / "run-queue.json"
            expected_queue = build_queue(data, args.run_id, preflight)
            if not queue_path.exists():
                run_dir.mkdir(parents=True, exist_ok=True)
                queue = expected_queue
                queue_path.write_text(json.dumps(queue, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            else:
                queue = json.loads(queue_path.read_text(encoding="utf-8"))
                validate_frozen_queue(queue, expected_queue)
            if len(queue) != len(data["cases"]):
                raise ValueError("frozen queue length differs from dataset")
            records = execute_queue(queue, run_dir, args.adapter_command, args.timeout_seconds)
            (run_dir / "gold-run-records.json").write_text(json.dumps(records, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            counts: dict[str, int] = {}
            for record in records:
                counts[record["execution_status"]] = counts.get(record["execution_status"], 0) + 1
            summary = {"run_id": args.run_id, "records": len(records), "execution_status_counts": counts, "independent_evaluation_status": "NOT_ASSESSED", "source_dataset_mutated": False}
            (run_dir / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            print(json.dumps(summary, ensure_ascii=False, indent=2))
            return 0 if not any(record["execution_status"] == "ADAPTER_FAILED" for record in records) else 3
    except Exception as exc:  # CLI boundary; preserve diagnostic in exit code.
        print(f"qualification error: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
