#!/usr/bin/env python3
"""Cryptographic verification helpers for qualification identity and release attestations."""
from __future__ import annotations
import base64
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

try:
    from cryptography.exceptions import InvalidSignature
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey
except ImportError as exc:  # pragma: no cover - dependency diagnostic
    raise RuntimeError("cryptography>=41,<47 is required for signed qualification evidence") from exc


def canonical_bytes(value: dict[str, Any]) -> bytes:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")


def parse_time(value: Any) -> datetime:
    parsed = datetime.fromisoformat(str(value).replace("Z", "+00:00"))
    if parsed.tzinfo is None:
        raise ValueError("timestamp must include a timezone")
    return parsed.astimezone(timezone.utc)


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def safe_resolve(root: Path, relative: str) -> Path:
    rel = Path(relative)
    if not relative or rel.is_absolute() or ".." in rel.parts or "\\" in relative:
        raise ValueError(f"unsafe attestation path: {relative!r}")
    base = root.resolve()
    path = (base / rel).resolve()
    if base not in path.parents or not path.is_file():
        raise ValueError(f"attestation is missing or outside evidence root: {relative}")
    return path


def load_trust_store(path: Path) -> dict[str, dict[str, Any]]:
    doc = json.loads(path.read_text(encoding="utf-8"))
    if doc.get("schema_version") != "1.0.0" or not isinstance(doc.get("keys"), list):
        raise ValueError("unsupported or malformed trust store")
    records: dict[str, dict[str, Any]] = {}
    for item in doc["keys"]:
        key_id = item.get("key_id")
        if not key_id or key_id in records:
            raise ValueError("trust store key_id values must be present and unique")
        if item.get("algorithm") != "Ed25519":
            raise ValueError(f"unsupported algorithm for trust key {key_id}")
        public = base64.b64decode(item.get("public_key_base64", ""), validate=True)
        if len(public) != 32:
            raise ValueError(f"Ed25519 public key {key_id} must be 32 bytes")
        item = dict(item)
        item["_public_key"] = Ed25519PublicKey.from_public_bytes(public)
        records[key_id] = item
    return records


def verify_signed_envelope(
    envelope: dict[str, Any], trust: dict[str, dict[str, Any]], *,
    expected_type: str | None = None, expected_role: str | None = None,
    expected_claims: dict[str, Any] | None = None,
    now: datetime | None = None,
) -> dict[str, Any]:
    payload = envelope.get("payload")
    signature = envelope.get("signature")
    if not isinstance(payload, dict) or not isinstance(signature, dict):
        raise ValueError("signed envelope must contain payload and signature objects")
    if payload.get("schema_version") != "1.0.0":
        raise ValueError("unsupported attestation payload schema_version")
    if expected_type and payload.get("attestation_type") != expected_type:
        raise ValueError(f"attestation_type must be {expected_type}")
    key_id = signature.get("key_id")
    key = trust.get(key_id)
    if not key:
        raise ValueError(f"untrusted signing key: {key_id}")
    if signature.get("algorithm") != "Ed25519" or key.get("algorithm") != "Ed25519":
        raise ValueError("only Ed25519 attestations are accepted")
    issued = parse_time(payload.get("issued_at"))
    expires = parse_time(payload.get("expires_at"))
    current = (now or datetime.now(timezone.utc)).astimezone(timezone.utc)
    if issued > current:
        raise ValueError("attestation issued_at is in the future")
    if expires <= current:
        raise ValueError("attestation has expired")
    if expires <= issued:
        raise ValueError("attestation expires_at must be later than issued_at")
    if key.get("valid_from") and issued < parse_time(key["valid_from"]):
        raise ValueError("attestation was issued before signing key validity")
    if key.get("valid_until") and current > parse_time(key["valid_until"]):
        raise ValueError("signing key is outside its validity period")
    allowed = set(key.get("trusted_for", []))
    atype = payload.get("attestation_type")
    if atype not in allowed and "*" not in allowed:
        raise ValueError(f"signing key {key_id} is not trusted for {atype}")
    signature_bytes = base64.b64decode(signature.get("value", ""), validate=True)
    try:
        key["_public_key"].verify(signature_bytes, canonical_bytes(payload))
    except InvalidSignature as exc:
        raise ValueError("Ed25519 signature verification failed") from exc
    subject = payload.get("subject", {})
    if expected_role and subject.get("role") != expected_role:
        raise ValueError(f"attestation subject role must be {expected_role}")
    for path, expected in (expected_claims or {}).items():
        value: Any = payload
        for part in path.split("."):
            value = value.get(part) if isinstance(value, dict) else None
        if value != expected:
            raise ValueError(f"attestation claim {path} mismatch: expected {expected!r}, got {value!r}")
    return payload


def verify_attestation_ref(
    reference: dict[str, Any], root: Path, trust: dict[str, dict[str, Any]], *,
    expected_type: str, expected_role: str | None = None,
    expected_claims: dict[str, Any] | None = None,
) -> tuple[dict[str, Any], dict[str, str]]:
    if not isinstance(reference, dict):
        raise ValueError("attestation reference must be an object")
    path = safe_resolve(root, str(reference.get("path", "")))
    actual_hash = sha256_file(path)
    if actual_hash.lower() != str(reference.get("sha256", "")).lower():
        raise ValueError(f"attestation SHA-256 mismatch: {reference.get('path')}")
    envelope = json.loads(path.read_text(encoding="utf-8"))
    payload = verify_signed_envelope(envelope, trust, expected_type=expected_type,
                                     expected_role=expected_role, expected_claims=expected_claims)
    return payload, {"path": str(reference["path"]), "sha256": actual_hash}


def verify_identity_pair(
    document: dict[str, Any], root: Path, trust_path: Path, *,
    role_a: str, role_b: str, identity_a_field: str, identity_b_field: str,
    campaign_id: str | None = None, package_sha256: str | None = None,
    repository_commit: str | None = None,
    ref_names: tuple[str, str] = ("agent", "reviewer"),
    extra_expected_claims: dict[str, Any] | None = None,
) -> tuple[dict[str, Any], dict[str, Any]]:
    refs = document.get("identity_attestations")
    if not isinstance(refs, dict):
        raise ValueError("completed campaign requires identity_attestations references")
    trust = load_trust_store(trust_path)
    expected = {k: v for k, v in {
        "scope.campaign_id": campaign_id,
        "scope.package_sha256": package_sha256,
        "scope.repository_commit": repository_commit,
    }.items() if v is not None}
    for claim, value in (extra_expected_claims or {}).items():
        if claim in expected and expected[claim] != value:
            raise ValueError(f"conflicting expected attestation claim: {claim}")
        expected[claim] = value
    payloads = []
    for ref_name, role, identity_field in zip(ref_names, (role_a, role_b), (identity_a_field, identity_b_field)):
        payload, _ = verify_attestation_ref(refs.get(ref_name), root, trust, expected_type="IDENTITY",
                                            expected_role=role, expected_claims=expected)
        subject = payload.get("subject", {})
        if subject.get("identity") != document.get(identity_field):
            raise ValueError(f"{ref_name} signed identity does not match {identity_field}")
        if not subject.get("principal_id") or not subject.get("session_id"):
            raise ValueError(f"{ref_name} attestation requires principal_id and session_id")
        payloads.append(payload)
    subject_a, subject_b = (p.get("subject", {}) for p in payloads)
    if subject_a.get("principal_id") == subject_b.get("principal_id"):
        raise ValueError("review independence failed: principal_id is identical")
    if subject_a.get("session_id") == subject_b.get("session_id"):
        raise ValueError("review independence failed: session_id is identical")
    return payloads[0], payloads[1]



def verify_independent_approver_subject(
    subject: dict[str, Any], expected_identity: str,
    forbidden_subjects: list[dict[str, Any]] | None = None,
) -> None:
    """Require a signed approver subject to match the named authority and be independent."""
    if not isinstance(subject, dict):
        raise ValueError("release approver subject must be an object")
    if subject.get("identity") != expected_identity:
        raise ValueError("signed release subject identity does not match authorized approver identity")
    for field in ("identity", "principal_id", "session_id"):
        if not isinstance(subject.get(field), str) or not subject[field].strip():
            raise ValueError(f"release approver subject requires {field}")
    for other in (forbidden_subjects or []):
        if not isinstance(other, dict):
            continue
        if subject.get("principal_id") == other.get("principal_id"):
            raise ValueError("release approver principal must be independent from campaign participants and result reviewers")
        if subject.get("session_id") == other.get("session_id"):
            raise ValueError("release approver session must be independent from campaign participants and result reviewers")


def verify_result_attestation(
    result_path: Path, attestation_path: Path, trust_path: Path, *,
    result_type: str, result_status: str, package_sha256: str,
    repository_commit: str, campaign_id: str | None = None,
    forbidden_subjects: list[dict[str, Any]] | None = None,
) -> dict[str, Any]:
    """Verify a detached independent signature over the exact qualification result bytes."""
    if not result_path.is_file() or not attestation_path.is_file():
        raise ValueError("result file and detached result attestation must both exist")
    result_digest = sha256_file(result_path)
    envelope = json.loads(attestation_path.read_text(encoding="utf-8"))
    claims = {
        "scope.result_type": result_type,
        "scope.result_sha256": result_digest,
        "scope.result_status": result_status,
        "scope.package_sha256": package_sha256,
        "scope.repository_commit": repository_commit,
    }
    if campaign_id is not None:
        claims["scope.campaign_id"] = campaign_id
    payload = verify_signed_envelope(
        envelope, load_trust_store(trust_path), expected_type="QUALIFICATION_RESULT",
        expected_role="QUALIFICATION_REVIEWER", expected_claims=claims,
    )
    subject = payload.get("subject", {})
    for field in ("identity", "principal_id", "session_id"):
        if not isinstance(subject.get(field), str) or not subject[field].strip():
            raise ValueError(f"qualification result attestation subject requires {field}")
    for other in (forbidden_subjects or []):
        if not isinstance(other, dict):
            continue
        if subject.get("principal_id") == other.get("principal_id"):
            raise ValueError("qualification result attestor must be independent from campaign agents/reviewers (principal_id collision)")
        if subject.get("session_id") == other.get("session_id"):
            raise ValueError("qualification result attestor must use an independent session")
    return payload
