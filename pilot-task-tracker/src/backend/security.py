"""Security helpers for TaskFlow API (implements security-engineer controls)."""

from __future__ import annotations

import hmac


def verify_bearer_token(auth_header: str | None, expected_token: str) -> bool:
    """Validate Authorization: Bearer <token> using constant-time comparison."""
    if not auth_header or not expected_token:
        return False
    prefix = "Bearer "
    if not auth_header.startswith(prefix):
        return False
    supplied = auth_header[len(prefix):].strip()
    if not supplied:
        return False
    return hmac.compare_digest(supplied.encode("utf-8"), expected_token.encode("utf-8"))
