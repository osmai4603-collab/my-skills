#!/usr/bin/env python3
"""Sign an attestation payload with an Ed25519 PEM key held by a trusted authority."""
from __future__ import annotations
import argparse, base64, json
from pathlib import Path
from cryptography.hazmat.primitives.serialization import load_pem_private_key
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from attestation_security import canonical_bytes

def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--payload", type=Path, required=True)
    ap.add_argument("--private-key-pem", type=Path, required=True)
    ap.add_argument("--key-id", required=True)
    ap.add_argument("--output", type=Path, required=True)
    args = ap.parse_args()
    payload = json.loads(args.payload.read_text(encoding="utf-8"))
    if payload.get("schema_version") != "1.0.0" or not payload.get("attestation_type"):
        raise SystemExit("FAIL: payload must declare schema_version=1.0.0 and attestation_type")
    key = load_pem_private_key(args.private_key_pem.read_bytes(), password=None)
    if not isinstance(key, Ed25519PrivateKey):
        raise SystemExit("FAIL: signing requires an Ed25519 private key")
    signature = key.sign(canonical_bytes(payload))
    envelope = {"payload": payload, "signature": {"algorithm": "Ed25519", "key_id": args.key_id,
                                                        "value": base64.b64encode(signature).decode("ascii")}}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(envelope, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"SIGNED: {args.output} (key_id={args.key_id}, type={payload['attestation_type']})")
    return 0
if __name__ == "__main__":
    raise SystemExit(main())
