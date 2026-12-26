"""Verify HotAPI HMAC-SHA256 webhook signatures (constant-time, replay-safe).

Header format:
    HotAPI-Signature: t=<unix_seconds>,v1=<hmac_sha256_hex>
Signed payload:
    <unix_seconds>.<raw_request_body_bytes>
"""

from __future__ import annotations

import hashlib
import hmac
import re
import time

TOLERANCE_SECONDS = 300


def verify_hotapi_signature(
    secret: str,
    signature_header: str,
    raw_body: bytes,
    *,
    tolerance_seconds: int = TOLERANCE_SECONDS,
    now: int | None = None,
) -> bool:
    t_match = re.search(r"t=([^,]+)", signature_header)
    v1_match = re.search(r"v1=([^,]+)", signature_header)
    if not t_match or not v1_match:
        return False

    timestamp_str = t_match.group(1).strip()
    signature = v1_match.group(1).strip()
    try:
        timestamp = int(timestamp_str)
    except ValueError:
        return False

    current = int(time.time()) if now is None else now
    if abs(current - timestamp) > tolerance_seconds:
        return False

    signed_payload = f"{timestamp_str}.".encode("utf-8") + raw_body
    expected = hmac.new(secret.encode("utf-8"), signed_payload, hashlib.sha256).hexdigest()
    return hmac.compare_digest(signature, expected)


if __name__ == "__main__":
    demo_secret = "whsec_demo_secret"
    demo_body = b'{"event":"task.succeeded","data":{"id":"task_123","status":"succeeded"}}'
    now_ts = int(time.time())
    sig = hmac.new(demo_secret.encode(), f"{now_ts}.".encode() + demo_body, hashlib.sha256).hexdigest()
    header = f"t={now_ts},v1={sig}"
    assert verify_hotapi_signature(demo_secret, header, demo_body, now=now_ts)
    assert not verify_hotapi_signature("whsec_wrong", header, demo_body, now=now_ts)
    assert not verify_hotapi_signature(demo_secret, header, demo_body, now=now_ts + 600)
    print("Webhook signature verification self-test passed.")
