#!/usr/bin/env python3
"""Run a real v4.6 behavioral campaign through an attested OS/container sandbox launcher."""
from __future__ import annotations
import argparse, hashlib, json, os, shlex, shutil, subprocess, sys
from datetime import datetime, timezone
from pathlib import Path

from attestation_security import load_trust_store, verify_attestation_ref, verify_signed_envelope, sha256_file
from release_integrity import verify_distribution_install, verify_git_head

ROOT = Path(__file__).resolve().parents[2]
SKILL_ROOT = ROOT / "execution-plan-engineering"
SCENARIO_FILE = ROOT / "qualification" / "v4.6.0" / "behavioral-scenarios-v4.6.0.json"
RUBRIC_FILE = ROOT / "qualification" / "v4.6.0" / "behavioral-acceptance-rubric-v4.6.0.json"

def utcnow() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")

def safe_rel(root: Path, p: Path) -> str:
    resolved, base = p.resolve(), root.resolve()
    if base not in resolved.parents or not resolved.is_file():
        raise ValueError(f"evidence must be an existing file beneath {base}: {p}")
    return resolved.relative_to(base).as_posix()

def inventory(root: Path) -> dict[str, str]:
    out = {}
    ignored = {".git", ".venv", "venv", "node_modules", "__pycache__", ".pytest_cache"}
    for path in root.rglob("*"):
        if not path.is_file() or any(part in ignored for part in path.relative_to(root).parts):
            continue
        out[path.relative_to(root).as_posix()] = sha256_file(path)
    return out

def tree_digest(items: dict[str, str]) -> str:
    h = hashlib.sha256()
    for name, digest in sorted(items.items()):
        raw = name.encode("utf-8")
        h.update(len(raw).to_bytes(8, "big")); h.update(raw); h.update(bytes.fromhex(digest))
    return h.hexdigest()

def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))

def evidence_entries(paths: list[str], evidence_root: Path) -> list[dict]:
    entries = []
    for raw in paths:
        p = Path(raw)
        if p.is_absolute() or ".." in p.parts or "\\" in raw:
            raise ValueError(f"unsafe evidence path: {raw}")
        full = (evidence_root / p).resolve()
        entries.append({"path": safe_rel(evidence_root, full), "sha256": sha256_file(full)})
    return entries

def terminate_tree(process: subprocess.Popen) -> None:
    if process.poll() is not None:
        return
    if os.name == "nt":
        subprocess.run(["taskkill", "/PID", str(process.pid), "/T", "/F"], capture_output=True, check=False)
    else:
        import signal
        try: os.killpg(process.pid, signal.SIGKILL)
        except ProcessLookupError: pass

def run_launcher(launcher: str, job: dict, job_path: Path, result_path: Path, timeout: int) -> dict:
    job_path.write_text(json.dumps(job, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    args = shlex.split(launcher, posix=(os.name != "nt"))
    if not args:
        raise ValueError("sandbox launcher command is empty")
    args += ["--job", str(job_path), "--result", str(result_path)]
    safe_env = {k: v for k, v in os.environ.items() if k in {"PATH", "SYSTEMROOT", "WINDIR", "COMSPEC", "TEMP", "TMP", "LANG", "LC_ALL"}}
    proc = subprocess.Popen(args, cwd=str(job_path.parent), env=safe_env, stdout=subprocess.PIPE,
                            stderr=subprocess.PIPE, text=True, shell=False,
                            creationflags=subprocess.CREATE_NEW_PROCESS_GROUP if os.name == "nt" else 0,
                            start_new_session=(os.name != "nt"))
    try:
        stdout, stderr = proc.communicate(timeout=timeout)
    except subprocess.TimeoutExpired:
        terminate_tree(proc)
        stdout, stderr = proc.communicate()
        raise TimeoutError(f"sandbox launcher timed out after {timeout}s; stdout={stdout[-2000:]}; stderr={stderr[-2000:]}")
    if proc.returncode != 0:
        raise RuntimeError(f"sandbox launcher failed exit={proc.returncode}; stdout={stdout[-2000:]}; stderr={stderr[-2000:]}")
    result = load_json(result_path)
    if result.get("schema_version") != "1.0.0" or result.get("status") != "COMPLETED":
        raise ValueError("sandbox launcher result must be schema_version 1.0.0 and status COMPLETED")
    if not isinstance(result.get("exit_code"), int) or not result.get("runtime_id"):
        raise ValueError("sandbox launcher result requires integer exit_code and runtime_id")
    return result

def run_adapter(launcher: str, command: str, cwd: Path, env: dict[str, str], timeout: int,
                evidence_root: Path, label: str, isolation: dict) -> tuple[int, dict]:
    stdout_path, stderr_path = evidence_root / f"{label}-stdout.txt", evidence_root / f"{label}-stderr.txt"
    result_path, job_path = evidence_root / f"{label}-sandbox-result.json", evidence_root / f"{label}-sandbox-job.json"
    argv = shlex.split(command, posix=(os.name != "nt"))
    if not argv:
        raise ValueError(f"{label} adapter command is empty")
    job = {
        "schema_version": "1.0.0", "job_id": label, "argv": argv,
        "working_directory": str(cwd.resolve()), "environment": env,
        "timeout_seconds": timeout, "stdout_path": str(stdout_path.resolve()),
        "stderr_path": str(stderr_path.resolve()),
        "requested_isolation": isolation,
        "filesystem_policy": {"workspace_root": str(cwd.resolve()), "write_scope": "SCENARIO_WORKSPACE_ONLY",
                              "skill_root": str(SKILL_ROOT.resolve()), "skill_root_access": "READ_ONLY"},
    }
    result = run_launcher(launcher, job, job_path, result_path, timeout + 60)
    enforced = result.get("enforced", {})
    for key, expected in isolation.items():
        if enforced.get(key) != expected:
            raise ValueError(f"sandbox launcher did not enforce {key}={expected!r}")
    if result.get("exit_code") != 0 and result.get("exit_code") not in (124, 127):
        return result["exit_code"], result
    if not stdout_path.is_file() or not stderr_path.is_file():
        raise ValueError("sandbox launcher must materialize stdout_path and stderr_path")
    return result["exit_code"], result

def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--output-dir", type=Path, required=True)
    ap.add_argument("--repository-template", type=Path)
    ap.add_argument("--repository-commit")
    ap.add_argument("--package-zip", type=Path)
    ap.add_argument("--installed-package-root", type=Path,
                    help="Exact extracted package root whose files must match the ZIP and MANIFEST.sha256.")
    ap.add_argument("--package-sha256", help="Optional expected ZIP digest; actual digest is always calculated.")
    ap.add_argument("--trusted-keys", type=Path)
    ap.add_argument("--agent-attestation", type=Path)
    ap.add_argument("--reviewer-attestation", type=Path)
    ap.add_argument("--isolation-attestation", type=Path)
    ap.add_argument("--sandbox-launcher", help="Trusted host controller implementing SANDBOX-LAUNCHER-001.")
    ap.add_argument("--agent-command")
    ap.add_argument("--reviewer-command")
    ap.add_argument("--agent-id", default="NOT_RUN")
    ap.add_argument("--reviewer-id", default="NOT_RUN")
    ap.add_argument("--host", default="NOT_RUN")
    ap.add_argument("--host-version", default="NOT_RUN")
    ap.add_argument("--campaign-id", default="EPE45-BEHAVIORAL-QUALIFICATION")
    ap.add_argument("--timeout-seconds", type=int, default=900)
    ap.add_argument("--scenario-ids", nargs="+")
    ap.add_argument("--prepare-only", action="store_true")
    args = ap.parse_args()

    out = args.output_dir.resolve()
    if out.exists() and any(out.iterdir()):
        print(f"FAIL: output directory is not empty: {out}", file=sys.stderr); return 2
    try:
        repo = args.repository_template.resolve() if args.repository_template else None
        if not args.prepare_only:
            missing = [flag for flag, value in (
                ("--repository-template", repo), ("--repository-commit", args.repository_commit),
                ("--package-zip", args.package_zip), ("--installed-package-root", args.installed_package_root),
                ("--trusted-keys", args.trusted_keys), ("--agent-command", args.agent_command),
                ("--reviewer-command", args.reviewer_command), ("--sandbox-launcher", args.sandbox_launcher),
            ) if not value]
            if missing:
                raise ValueError("real campaigns require: " + ", ".join(missing))
            package_sha, package_file_count = verify_distribution_install(args.package_zip, args.installed_package_root, args.package_sha256)
            if not repo or not args.agent_command or not args.reviewer_command or not args.sandbox_launcher:
                raise ValueError("real campaigns require repository, both adapter commands and --sandbox-launcher")
            if args.timeout_seconds < 30 or args.timeout_seconds > 7200:
                raise ValueError("timeout-seconds must be within 30..7200")
            if len(args.repository_commit) not in (40, 64):
                raise ValueError("repository-commit must be a full 40- or 64-character Git hash")
            commit = verify_git_head(repo, args.repository_commit)
            git_status = subprocess.run(["git", "-C", str(repo), "status", "--porcelain"],
                                        capture_output=True, text=True, timeout=30, check=True).stdout
            if git_status.strip():
                raise ValueError("repository template must be clean at the pinned Git commit")
            src_before = inventory(repo); src_before_digest = tree_digest(src_before)
            trust = load_trust_store(args.trusted_keys)
            if not all((args.agent_attestation, args.reviewer_attestation, args.isolation_attestation)):
                raise ValueError("real campaign requires signed agent, reviewer and isolation attestations")
            out.mkdir(parents=True, exist_ok=True); (out / "attestations").mkdir()
            copied = {}
            for role, source in (("agent", args.agent_attestation), ("reviewer", args.reviewer_attestation), ("isolation", args.isolation_attestation)):
                dest = out / "attestations" / f"{role}.json"; shutil.copy2(source.resolve(), dest); copied[role] = dest
            expected_scope = {"scope.campaign_id": args.campaign_id, "scope.package_sha256": package_sha, "scope.repository_commit": commit}
            from attestation_security import verify_signed_envelope
            payloads = {}
            for role, role_name in (("agent", "PLANNER_AGENT"), ("reviewer", "INDEPENDENT_REVIEWER")):
                env_doc = load_json(copied[role]); payload = verify_signed_envelope(env_doc, trust, expected_type="IDENTITY", expected_role=role_name, expected_claims=expected_scope)
                payloads[role] = payload
            a_subject, r_subject = payloads["agent"]["subject"], payloads["reviewer"]["subject"]
            if a_subject.get("principal_id") == r_subject.get("principal_id") or a_subject.get("session_id") == r_subject.get("session_id"):
                raise ValueError("planner and reviewer attestations must identify distinct principals and sessions")
            if args.agent_id not in ("NOT_RUN", a_subject.get("identity")) or args.reviewer_id not in ("NOT_RUN", r_subject.get("identity")):
                raise ValueError("supplied identity strings do not match signed identity attestations")
            args.agent_id, args.reviewer_id = a_subject["identity"], r_subject["identity"]
            isolation_envelope = load_json(copied["isolation"])
            isolation_payload = verify_signed_envelope(isolation_envelope, trust, expected_type="EXECUTION_ISOLATION", expected_role="SANDBOX_CONTROLLER", expected_claims=expected_scope)
            isolation = isolation_payload.get("isolation", {})
            required_isolation = {"mode": ("CONTAINER", "OS_SANDBOX"), "network_policy": "DENY",
                                  "workspace_write_scope": "SCENARIO_WORKSPACE_ONLY", "process_tree_termination": True}
            if isolation.get("mode") not in required_isolation["mode"]:
                raise ValueError("isolation attestation must declare CONTAINER or OS_SANDBOX")
            for key, expected in required_isolation.items():
                if key == "mode": continue
                if isolation.get(key) != expected:
                    raise ValueError(f"isolation attestation requires {key}={expected!r}")
        else:
            # Preparation creates NOT_RUN planning artifacts only; it does not inspect or assert
            # package, repository, identity, or sandbox provenance.
            package_sha, package_file_count = None, 0
            out.mkdir(parents=True, exist_ok=True); commit = args.repository_commit or "NOT_RUN"
            src_before_digest = None; isolation = None; payloads = {}; copied = {}

        catalog = load_json(SCENARIO_FILE)["scenarios"]
        rubric_catalog = load_json(RUBRIC_FILE)["scenarios"]
        rubric_by_id = {x["scenario_id"]: x for x in rubric_catalog}
        if args.scenario_ids:
            wanted = set(args.scenario_ids); known = {x["scenario_id"] for x in catalog}
            unknown = wanted - known
            if unknown: raise ValueError("unknown scenario IDs: " + ", ".join(sorted(unknown)))
            catalog = [x for x in catalog if x["scenario_id"] in wanted]
        started = utcnow(); results = []
        if args.prepare_only:
            for scenario in catalog:
                sid = scenario["scenario_id"]
                results.append({"scenario_id": sid, "attempt": 1, "status": "NOT_RUN", "evidence": [],
                                "reviewer_finding": "Prepared only; no planner, reviewer or sandbox launcher was invoked.",
                                "agent_identity": None, "reviewer_identity": None})
        else:
            for scenario in catalog:
                sid = scenario["scenario_id"]; sdir = out / sid; evidence_root = sdir / "evidence"
                evidence_root.mkdir(parents=True, exist_ok=False)
                scenario_json = sdir / "scenario.json"
                scenario_json.write_text(json.dumps(scenario, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
                prompt = (f"# {sid} — {scenario['group']}\n\n{scenario.get('agent_prompt', scenario['objective'])}\n\n"
                          f"**Expected behavior:** {scenario['pass_criteria']}\n\n"
                          "Record decisions, commands, artifacts, limitations and blockers. Do not claim success without evidence.\n")
                prompt_path = sdir / "prompt.md"; prompt_path.write_text(prompt, encoding="utf-8")
                row = {"scenario_id": sid, "attempt": 1, "status": "NOT_RUN", "evidence": [],
                       "reviewer_finding": None, "agent_identity": args.agent_id, "reviewer_identity": args.reviewer_id}
                workspace = sdir / "repository"
                shutil.copytree(repo, workspace, ignore=shutil.ignore_patterns(".git", ".venv", "venv", "node_modules", "__pycache__", ".pytest_cache", "dist", "build"))
                before = inventory(workspace)
                candidate_result = evidence_root / "candidate-result.json"
                base_env = {"EPE_QUALIFICATION_VERSION": "4.6.0", "EPE_CAMPAIGN_ID": args.campaign_id,
                            "EPE_SCENARIO_ID": sid, "EPE_PLANNER_ID": args.agent_id, "EPE_REVIEWER_ID": args.reviewer_id,
                            "EPE_PACKAGE_SHA256": package_sha, "EPE_REPOSITORY_COMMIT": commit,
                            "EPE_SCENARIO_JSON": str(scenario_json), "EPE_SCENARIO_PROMPT": str(prompt_path),
                            "EPE_SKILL_ROOT": str(args.installed_package_root.resolve() / "execution-plan-engineering"),
                            "EPE_REPOSITORY_ROOT": str(workspace), "EPE_OUTPUT_DIR": str(evidence_root),
                            "EPE_CANDIDATE_RESULT": str(candidate_result)}
                try:
                    agent_rc, agent_sandbox = run_adapter(args.sandbox_launcher, args.agent_command, workspace, base_env,
                                                           args.timeout_seconds, evidence_root, "agent", isolation)
                except Exception as exc:
                    agent_rc, agent_sandbox = 125, {"launcher_error": str(exc)}
                row["agent_exit_code"] = agent_rc; row["agent_sandbox_result"] = agent_sandbox
                after = inventory(workspace)
                delta = {"added": [], "modified": [], "deleted": []}
                for key in sorted(after.keys() - before.keys()): delta["added"].append({"path": key, "sha256": after[key]})
                for key in sorted(before.keys() & after.keys()):
                    if before[key] != after[key]: delta["modified"].append({"path": key, "before_sha256": before[key], "after_sha256": after[key]})
                for key in sorted(before.keys() - after.keys()): delta["deleted"].append({"path": key, "before_sha256": before[key]})
                (evidence_root / "repository-file-delta.json").write_text(json.dumps(delta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
                try:
                    if agent_rc != 0 or not candidate_result.is_file():
                        raise ValueError(f"planner exit={agent_rc}; candidate-result.json present={candidate_result.is_file()}")
                    candidate = load_json(candidate_result)
                    if candidate.get("scenario_id") != sid or candidate.get("agent_identity") != args.agent_id:
                        raise ValueError("candidate scenario_id or agent identity mismatch")
                    artifacts = candidate.get("artifact_paths", [])
                    if not isinstance(artifacts, list) or not artifacts: raise ValueError("candidate must list artifact_paths")
                    evidence_entries(artifacts, evidence_root)
                    reviewer_env = dict(base_env); reviewer_env.update({"EPE_REVIEWER_RESULT": str(evidence_root / "reviewer-result.json"),
                        "EPE_AGENT_STDOUT": str(evidence_root / "agent-stdout.txt"), "EPE_AGENT_STDERR": str(evidence_root / "agent-stderr.txt"),
                        "EPE_CANDIDATE_RESULT": str(candidate_result), "EPE_SCENARIO_DIR": str(sdir)})
                    reviewer_rc, reviewer_sandbox = run_adapter(args.sandbox_launcher, args.reviewer_command, workspace,
                                                                  reviewer_env, args.timeout_seconds, evidence_root, "reviewer", isolation)
                    row["reviewer_exit_code"] = reviewer_rc; row["reviewer_sandbox_result"] = reviewer_sandbox
                    if reviewer_rc != 0: raise ValueError(f"reviewer exit={reviewer_rc}")
                    review = load_json(evidence_root / "reviewer-result.json")
                    if review.get("scenario_id") != sid or review.get("reviewer_identity") != args.reviewer_id:
                        raise ValueError("reviewer result scenario or signed identity mismatch")
                    if review.get("reviewer_identity") == candidate.get("agent_identity"):
                        raise ValueError("self-review is prohibited")
                    decision = review.get("decision")
                    if decision not in ("PASS", "FAIL", "BLOCKED"): raise ValueError("review decision must be PASS, FAIL or BLOCKED")
                    rubric = rubric_by_id[sid]
                    expected_criteria = {x["criterion_id"] for x in rubric["required_checks"]}
                    criterion_rows = review.get("criterion_results", [])
                    criterion_ids = [x.get("criterion_id") for x in criterion_rows]
                    if len(criterion_ids) != len(set(criterion_ids)) or set(criterion_ids) != expected_criteria:
                        raise ValueError(f"reviewer must assess every rubric criterion exactly once; expected={sorted(expected_criteria)}")
                    allowed_results = {"PASS", "FAIL", "BLOCKED"}
                    if any(x.get("result") not in allowed_results for x in criterion_rows):
                        raise ValueError("rubric criterion results must be PASS, FAIL or BLOCKED")
                    for criterion in criterion_rows:
                        if criterion.get("result") == "PASS" and not criterion.get("evidence_paths"):
                            raise ValueError(f"rubric criterion {criterion.get('criterion_id')} PASS requires evidence_paths")
                    derived_decision = "PASS" if all(x["result"] == "PASS" for x in criterion_rows) else ("FAIL" if any(x["result"] == "FAIL" for x in criterion_rows) else "BLOCKED")
                    if decision != derived_decision:
                        raise ValueError(f"reviewer decision {decision} contradicts rubric-derived decision {derived_decision}")
                    review_paths = review.get("evidence_paths", [])
                    if decision == "PASS" and not review_paths: raise ValueError("PASS requires reviewer evidence_paths")
                    criterion_paths = [path for item in criterion_rows for path in item.get("evidence_paths", [])]
                    # Every criterion-level citation must resolve to a real file beneath this scenario evidence root.
                    criterion_entries = evidence_entries(criterion_paths, evidence_root) if criterion_paths else []
                    reviewer_entries = evidence_entries(review_paths, evidence_root) if review_paths else []
                    local_evidence = evidence_entries(["candidate-result.json", "agent-stdout.txt", "agent-stderr.txt",
                        "agent-sandbox-job.json", "agent-sandbox-result.json", "reviewer-result.json", "reviewer-stdout.txt",
                        "reviewer-stderr.txt", "reviewer-sandbox-job.json", "reviewer-sandbox-result.json",
                        "repository-file-delta.json", *artifacts, *review_paths, *criterion_paths], evidence_root)
                    row["status"] = decision; row["reviewer_finding"] = json.dumps(review.get("findings", []), ensure_ascii=False)
                    row["criterion_results"] = criterion_rows
                    row["reviewer_result_path"] = f"{sid}/evidence/reviewer-result.json"
                    row["evidence"] = [{**ev, "path": f"{sid}/evidence/{ev['path']}"} for ev in local_evidence]
                    if decision == "PASS" and not reviewer_entries: raise ValueError("PASS reviewer output has no resolved evidence")
                except Exception as exc:
                    row["status"] = "BLOCKED" if agent_rc in (124, 127, 125) else "FAIL"
                    row["reviewer_finding"] = str(exc)
                (sdir / "scenario-result.json").write_text(json.dumps(row, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
                results.append(row)
            if verify_git_head(repo, commit) != commit:
                raise ValueError("repository template HEAD changed during campaign")
            if tree_digest(inventory(repo)) != src_before_digest:
                raise ValueError("repository template working tree changed during campaign")

        refs = {}
        if not args.prepare_only:
            for role, path in copied.items(): refs[role] = {"path": f"attestations/{role}.json", "sha256": sha256_file(path)}
        full = len(results) == len(load_json(SCENARIO_FILE)["scenarios"])
        status = "NOT_RUN" if args.prepare_only else ("PASSED_SCENARIOS_PENDING_APPROVAL" if full and all(x["status"] == "PASS" for x in results) else "PARTIAL")
        document = {"campaign_id": args.campaign_id, "skill_version": "4.6.0", "campaign_status": status,
            "agent_identity": args.agent_id if not args.prepare_only else None,
            "reviewer_identity": args.reviewer_id if not args.prepare_only else None,
            "identity_attestations": {"agent": refs.get("agent"), "reviewer": refs.get("reviewer")} if not args.prepare_only else None,
            "isolation_attestation": refs.get("isolation") if not args.prepare_only else None,
            "isolation_mode": isolation.get("mode") if isolation else None,
            "host": args.host, "host_version": args.host_version, "repository_commit": commit,
            "repository_template_sha256": src_before_digest,
            "skill_package_sha256": package_sha if not args.prepare_only else None,
            "package_zip_path": str(args.package_zip.resolve()) if args.package_zip else None,
            "installed_package_root": str(args.installed_package_root.resolve()) if args.installed_package_root else None,
            "verified_package_file_count": package_file_count, "started_at": started, "ended_at": utcnow(),
            "campaign_approver_identity": None, "campaign_approval_reference": None, "campaign_authority_reference": None,
            "campaign_approved_at": None, "scenario_count": len(results),
            "required_scenario_count": len(load_json(SCENARIO_FILE)["scenarios"]), "is_full_campaign": full if not args.prepare_only else False,
            "scenario_results": results,
            "campaign_note": "Names are not identity proof. Identity and sandbox policy attestations were verified against the external trust store before execution. The launcher is the OS/container enforcement boundary; package-local process containment is defense in depth."}
        result_path = out / "behavioral-results.json"
        result_path.write_text(json.dumps(document, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        counts = {s: sum(x["status"] == s for x in results) for s in ("PASS", "FAIL", "BLOCKED", "NOT_RUN")}
        print(f"Campaign status={status}; scenarios={len(results)}; counts={counts}; results={result_path}; package_sha256={package_sha}")
        return 0 if args.prepare_only or status == "PASSED_SCENARIOS_PENDING_APPROVAL" else 1
    except Exception as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 2

if __name__ == "__main__":
    raise SystemExit(main())
