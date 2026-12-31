#!/usr/bin/env python3
"""Create a detached Ed25519 attestation binding exact qualification-result bytes."""
from __future__ import annotations
import argparse, base64, hashlib, json
from datetime import datetime, timedelta, timezone
from pathlib import Path
from cryptography.hazmat.primitives.serialization import load_pem_private_key
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from attestation_security import canonical_bytes

RESULT_TYPES = {
    "BEHAVIORAL_CAMPAIGN",
    "EDITOR_HOST_CAMPAIGN",
    "LIVE_EXECUTION_INTEGRATION",
    "REAL_PROJECT_AUDIT",
}

def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--results", type=Path, required=True)
    ap.add_argument("--result-type", choices=sorted(RESULT_TYPES), required=True)
    ap.add_argument("--reviewer-identity", required=True)
    ap.add_argument("--principal-id", required=True)
    ap.add_argument("--session-id", required=True)
    ap.add_argument("--key-id", required=True)
    ap.add_argument("--private-key-pem", type=Path, required=True)
    ap.add_argument("--output", type=Path, required=True)
    ap.add_argument("--validity-hours", type=int, default=72)
    a = ap.parse_args()
    try:
        if a.validity_hours < 1 or a.validity_hours > 720:
            raise ValueError("validity-hours must be within 1..720")
        if not all(x.strip() for x in (a.reviewer_identity, a.principal_id, a.session_id, a.key_id)):
            raise ValueError("reviewer identity, principal, session and key ID must be non-empty")
        document = json.loads(a.results.read_text(encoding="utf-8"))
        if document.get("campaign_status") not in {
            "PASSED_SCENARIOS_PENDING_APPROVAL", "PASSED_PENDING_RELEASE_APPROVAL",
            "PASSED_PENDING_APPROVAL", "ACCEPTED_PENDING_RELEASE_APPROVAL", "APPROVED", "PASSED", "REJECTED",
        }:
            raise ValueError("only a completed qualification result may be signed")
        if a.result_type == "EDITOR_HOST_CAMPAIGN":
            hosts = document.get("host_results", [])
            if len(hosts) != 2 or {h.get("host_id") for h in hosts} != {"vscode", "antigravity"}:
                raise ValueError("editor result attestation requires exactly VS Code and Antigravity results")
            if any(h.get("status") != "PASS" for h in hosts):
                raise ValueError("both editor host results must PASS before result attestation")
            packages = {h.get("skill_package_sha256") for h in hosts}
            commits = {h.get("repository_commit") for h in hosts}
            if len(packages) != 1 or len(commits) != 1:
                raise ValueError("both editor host results must use the same package digest and repository commit")
            package_sha, commit = next(iter(packages)), next(iter(commits))
            campaign_id = None
        else:
            package_sha = document.get("skill_package_sha256")
            commit = document.get("repository_commit")
            campaign_id = document.get("campaign_id")
        if not isinstance(package_sha, str) or len(package_sha) != 64:
            raise ValueError("qualification result requires skill_package_sha256")
        int(package_sha, 16)
        if not isinstance(commit, str) or len(commit) not in (40, 64):
            raise ValueError("qualification result requires full repository_commit")
        int(commit, 16)
        if a.result_type != "EDITOR_HOST_CAMPAIGN" and not campaign_id:
            raise ValueError("qualification result requires campaign_id")
        now = datetime.now(timezone.utc)
        payload = {
            "schema_version": "1.0.0",
            "attestation_type": "QUALIFICATION_RESULT",
            "subject": {
                "identity": a.reviewer_identity,
                "principal_id": a.principal_id,
                "session_id": a.session_id,
                "role": "QUALIFICATION_REVIEWER",
            },
            "scope": {
                "result_type": a.result_type,
                "result_sha256": hashlib.sha256(a.results.read_bytes()).hexdigest(),
                "result_status": document["campaign_status"],
                "package_sha256": package_sha,
                "repository_commit": commit,
            },
            "issued_at": now.isoformat(timespec="seconds"),
            "expires_at": (now + timedelta(hours=a.validity_hours)).isoformat(timespec="seconds"),
        }
        if campaign_id is not None:
            payload["scope"]["campaign_id"] = campaign_id
        private_key = load_pem_private_key(a.private_key_pem.read_bytes(), password=None)
        if not isinstance(private_key, Ed25519PrivateKey):
            raise ValueError("qualification result signing requires an Ed25519 private key")
        signature = private_key.sign(canonical_bytes(payload))
        envelope = {
            "payload": payload,
            "signature": {
                "algorithm": "Ed25519", "key_id": a.key_id,
                "value": base64.b64encode(signature).decode("ascii"),
            },
        }
        a.output.parent.mkdir(parents=True, exist_ok=True)
        a.output.write_text(json.dumps(envelope, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"SIGNED RESULT: type={a.result_type}; sha256={payload['scope']['result_sha256']}; output={a.output}")
        return 0
    except Exception as exc:
        print(f"FAIL: {exc}")
        return 2

if __name__ == "__main__":
    raise SystemExit(main())
