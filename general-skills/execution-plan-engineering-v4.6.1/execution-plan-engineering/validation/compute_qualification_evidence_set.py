#!/usr/bin/env python3
"""Compute the canonical digest of v4.5 qualification result files and detached signatures."""
from __future__ import annotations
import argparse, hashlib, json
from pathlib import Path
from attestation_security import canonical_bytes

def sha(path: Path) -> str:
    if not path.is_file():
        raise ValueError(f"missing evidence file: {path}")
    return hashlib.sha256(path.read_bytes()).hexdigest()

def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    for name in ("behavioral", "editors", "live-integration", "real-audit"):
        ap.add_argument(f"--{name}", type=Path, required=True)
        ap.add_argument(f"--{name}-attestation", type=Path, required=True)
    ap.add_argument("--output", type=Path)
    a = ap.parse_args()
    try:
        pairs = [
            ("BEHAVIORAL_CAMPAIGN", a.behavioral, a.behavioral_attestation),
            ("EDITOR_HOST_CAMPAIGN", a.editors, a.editors_attestation),
            ("LIVE_EXECUTION_INTEGRATION", a.live_integration, a.live_integration_attestation),
            ("REAL_PROJECT_AUDIT", a.real_audit, a.real_audit_attestation),
        ]
        rows = [{"result_type": kind, "result_sha256": sha(result),
                 "result_attestation_sha256": sha(attestation)}
                for kind, result, attestation in pairs]
        digest = hashlib.sha256(canonical_bytes({"schema_version": "1.0.0", "results": rows})).hexdigest()
        report = {"schema_version": "1.0.0", "qualification_evidence_set_sha256": digest, "results": rows}
        if a.output:
            a.output.parent.mkdir(parents=True, exist_ok=True)
            a.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(digest)
        return 0
    except Exception as exc:
        print(f"FAIL: {exc}")
        return 2

if __name__ == "__main__":
    raise SystemExit(main())
