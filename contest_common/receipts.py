from __future__ import annotations

import hashlib
import json
from typing import Any


def canonical_json(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def sha256(value: Any) -> str:
    raw = value if isinstance(value, str) else canonical_json(value)
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()


def seal(*, operation: str, input_value: Any, output_value: Any, model: str, mode: str,
         response_id: str | None = None) -> dict[str, Any]:
    input_sha = sha256(input_value)
    output_sha = sha256(output_value)
    payload = {
        "operation": operation,
        "input_sha256": input_sha,
        "output_sha256": output_sha,
        "model": model,
        "mode": mode,
        "response_id": response_id,
    }
    return {
        **payload,
        "receipt_sha256": sha256(payload),
        "seal_kind": "content_hash_unsigned",
        "note": "Tamper-evident content hash; not a signature or certification.",
    }
