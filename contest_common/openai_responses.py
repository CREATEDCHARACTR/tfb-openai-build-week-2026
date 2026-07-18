from __future__ import annotations

import json
import os
import urllib.error
import urllib.request
from dataclasses import dataclass
from pathlib import Path
from typing import Any


API_URL = "https://api.openai.com/v1/responses"
DEFAULT_MODEL = "gpt-5.6-sol"
LOCAL_ENV_FILE = Path(__file__).resolve().parents[1] / ".env"


class ModelUnavailable(RuntimeError):
    """The live model path was unavailable without exposing credentials or response bodies."""


class ModelContractError(RuntimeError):
    """The model returned an output that did not satisfy the public contract."""


def get_api_key() -> str:
    """Return the process key or the repo-local ignored key without mutating env."""
    process_key = os.environ.get("OPENAI_API_KEY", "").strip()
    if process_key:
        return process_key
    try:
        lines = LOCAL_ENV_FILE.read_text(encoding="utf-8").splitlines()
    except (FileNotFoundError, OSError, UnicodeError):
        return ""
    for raw_line in lines:
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        name, value = line.split("=", 1)
        if name.strip() != "OPENAI_API_KEY":
            continue
        key = value.strip().strip("\"'")
        if key and key != "PASTE_KEY_HERE":
            return key
    return ""


def live_model_available() -> bool:
    return bool(get_api_key())


@dataclass(frozen=True)
class StructuredResponse:
    data: dict[str, Any]
    response_id: str
    model: str
    usage: dict[str, Any]


def _extract_output_text(response: dict[str, Any]) -> str:
    for item in response.get("output") or []:
        if item.get("type") != "message":
            continue
        for content in item.get("content") or []:
            if content.get("type") == "output_text" and isinstance(content.get("text"), str):
                return content["text"]
    raise ModelContractError("response_missing_output_text")


def _is_type(value: Any, expected: str) -> bool:
    return {
        "object": isinstance(value, dict),
        "array": isinstance(value, list),
        "string": isinstance(value, str),
        "integer": isinstance(value, int) and not isinstance(value, bool),
        "number": isinstance(value, (int, float)) and not isinstance(value, bool),
        "boolean": isinstance(value, bool),
        "null": value is None,
    }.get(expected, True)


def validate_schema(value: Any, schema: dict[str, Any], path: str = "$") -> None:
    expected = schema.get("type")
    if expected and not _is_type(value, expected):
        raise ModelContractError(f"schema_type_mismatch:{path}:{expected}")
    allowed = schema.get("enum")
    if isinstance(allowed, list) and value not in allowed:
        raise ModelContractError(f"schema_enum_mismatch:{path}")
    if isinstance(value, dict):
        required = schema.get("required") or []
        missing = [key for key in required if key not in value]
        if missing:
            raise ModelContractError(f"schema_missing_required:{path}:{','.join(missing)}")
        properties = schema.get("properties") or {}
        if schema.get("additionalProperties") is False:
            extras = [key for key in value if key not in properties]
            if extras:
                raise ModelContractError(f"schema_extra_properties:{path}:{','.join(extras)}")
        for key, child in value.items():
            if key in properties:
                validate_schema(child, properties[key], f"{path}.{key}")
    if isinstance(value, list) and isinstance(schema.get("items"), dict):
        for index, child in enumerate(value):
            validate_schema(child, schema["items"], f"{path}[{index}]")


def structured_response(*, instructions: str, user_input: str, schema_name: str,
                        schema: dict[str, Any], model: str | None = None,
                        timeout_s: float = 90.0) -> StructuredResponse:
    api_key = get_api_key()
    if not api_key:
        raise ModelUnavailable("openai_api_key_missing")
    selected_model = (model or DEFAULT_MODEL).strip()
    payload = {
        "model": selected_model,
        "input": [
            {"role": "system", "content": instructions},
            {"role": "user", "content": user_input},
        ],
        "reasoning": {"effort": "low"},
        "text": {
            "verbosity": "low",
            "format": {
                "type": "json_schema",
                "name": schema_name,
                "schema": schema,
                "strict": True,
            },
        },
        "store": False,
    }
    request = urllib.request.Request(
        API_URL,
        data=json.dumps(payload).encode("utf-8"),
        method="POST",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
    )
    try:
        with urllib.request.urlopen(request, timeout=timeout_s) as response:
            raw = json.load(response)
    except urllib.error.HTTPError as exc:
        raise ModelUnavailable(f"openai_http_{exc.code}") from None
    except (urllib.error.URLError, TimeoutError):
        raise ModelUnavailable("openai_transport_unavailable") from None
    try:
        data = json.loads(_extract_output_text(raw))
    except json.JSONDecodeError:
        raise ModelContractError("response_output_not_json") from None
    validate_schema(data, schema)
    return StructuredResponse(
        data=data,
        response_id=str(raw.get("id") or "response_id_missing"),
        model=str(raw.get("model") or selected_model),
        usage=raw.get("usage") if isinstance(raw.get("usage"), dict) else {},
    )
