from __future__ import annotations

import json
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

EDITION = Path(__file__).resolve().parents[1]
port = 18111
proc = subprocess.Popen([sys.executable, "app.py", "--port", str(port)], cwd=EDITION,
                        stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
try:
    for _ in range(50):
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/health", timeout=1) as response:
                health = json.load(response)
            break
        except Exception:
            time.sleep(0.1)
    else:
        raise RuntimeError("server_unreachable")
    request = urllib.request.Request(f"http://127.0.0.1:{port}/api/analyze",
        data=json.dumps({"sample": True}).encode(), method="POST", headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(request, timeout=3) as response:
        result = json.load(response)
    assert health["stores_claims"] is False
    assert result["ok"] and result["mode"] == "fixture"
    assert result["receipt"]["seal_kind"] == "content_hash_unsigned"
    assert result["analysis"]["wounds"]
    print(json.dumps({"op": "bee.judge_test", "ok": True, "actions": ["started_clean_server", "loaded_locked_sample", "verified_receipt"],
                      "skips": ["live_model_not_required_for_fixture_judge_test"], "errors": [],
                      "metrics": {"wounds": len(result["analysis"]["wounds"]), "stores_claims": health["stores_claims"]},
                      "next": "set_OPENAI_API_KEY_and_run_live_claim"}, sort_keys=True))
finally:
    proc.terminate()
    try:
        proc.wait(timeout=3)
    except subprocess.TimeoutExpired:
        proc.kill()
