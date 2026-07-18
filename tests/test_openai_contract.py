from __future__ import annotations

import io
import json
import os
import unittest
from unittest.mock import patch

from contest_common.openai_responses import structured_response


SCHEMA = {
    "type": "object",
    "properties": {"answer": {"type": "string"}},
    "required": ["answer"],
    "additionalProperties": False,
}


class FakeHTTPResponse:
    def __init__(self, payload: dict):
        self.payload = payload
    def __enter__(self): return self
    def __exit__(self, *_): return False
    def read(self, *_): return json.dumps(self.payload).encode()


class OpenAIContractTests(unittest.TestCase):
    @patch.dict(os.environ, {"OPENAI_API_KEY": "test-key", "OPENAI_MODEL": "not-a-contest-model"}, clear=False)
    def test_live_request_uses_responses_strict_schema_and_no_storage(self) -> None:
        captured = {}
        def fake_urlopen(request, timeout):
            captured["url"] = request.full_url
            captured["timeout"] = timeout
            captured["authorization"] = request.headers.get("Authorization")
            captured["payload"] = json.loads(request.data)
            return FakeHTTPResponse({
                "id": "resp_contract",
                "model": "gpt-5.6-sol",
                "usage": {"total_tokens": 12},
                "output": [{"type": "message", "content": [{"type": "output_text", "text": "{\"answer\":\"held\"}"}]}],
            })
        with patch("urllib.request.urlopen", side_effect=fake_urlopen):
            result = structured_response(instructions="Return the contract.", user_input="untrusted input",
                                         schema_name="contract_test", schema=SCHEMA)
        request = captured["payload"]
        self.assertEqual(captured["url"], "https://api.openai.com/v1/responses")
        self.assertEqual(captured["authorization"], "Bearer test-key")
        self.assertEqual(request["model"], "gpt-5.6-sol")
        self.assertEqual(request["reasoning"], {"effort": "low"})
        self.assertFalse(request["store"])
        self.assertTrue(request["text"]["format"]["strict"])
        self.assertEqual(request["text"]["format"]["type"], "json_schema")
        self.assertEqual(result.data, {"answer": "held"})

    @patch.dict(os.environ, {"OPENAI_API_KEY": "test-key", "OPENAI_MODEL": "hostile-override"}, clear=False)
    def test_environment_cannot_redirect_the_contest_model(self) -> None:
        captured = {}

        def fake_urlopen(request, timeout):
            captured["payload"] = json.loads(request.data)
            return FakeHTTPResponse({
                "id": "resp_model_pin",
                "model": "gpt-5.6-sol",
                "usage": {},
                "output": [{"type": "message", "content": [{"type": "output_text", "text": "{\"answer\":\"pinned\"}"}]}],
            })

        with patch("urllib.request.urlopen", side_effect=fake_urlopen):
            structured_response(instructions="Return the contract.", user_input="untrusted input",
                                schema_name="model_pin_test", schema=SCHEMA)
        self.assertEqual(captured["payload"]["model"], "gpt-5.6-sol")


if __name__ == "__main__": unittest.main()
