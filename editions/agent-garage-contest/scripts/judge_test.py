from __future__ import annotations

import json
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

EDITION = Path(__file__).resolve().parents[1]
port = 18112
proc = subprocess.Popen([sys.executable, "app.py", "--port", str(port)], cwd=EDITION,
                        stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
try:
    for _ in range(50):
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/health", timeout=1) as response: health=json.load(response)
            break
        except Exception: time.sleep(.1)
    else: raise RuntimeError("server_unreachable")
    request=urllib.request.Request(f"http://127.0.0.1:{port}/api/compile", data=json.dumps({"sample":True}).encode(),
                                   method="POST", headers={"Content-Type":"application/json"})
    with urllib.request.urlopen(request,timeout=3) as response: result=json.load(response)
    assert health["executes_tools"] is False and health["stores_agents"] is False
    assert result["ok"] and result["mode"] == "fixture"
    states={step["decision"] for step in result["package"]["rehearsal"]["steps"]}
    assert states == {"allowed","human_review","denied"}
    print(json.dumps({"op":"garage.judge_test","ok":True,
                      "actions":["started_clean_server","compiled_locked_sample","verified_three_authority_states"],
                      "skips":["live_model_not_required_for_fixture_judge_test"],"errors":[],
                      "metrics":{"capabilities":len(result["package"]["capabilities"]),"authority_states":sorted(states),
                                 "executes_tools":health["executes_tools"],"stores_agents":health["stores_agents"]},
                      "next":"set_OPENAI_API_KEY_and_compile_live_agent"},sort_keys=True))
finally:
    proc.terminate()
    try: proc.wait(timeout=3)
    except subprocess.TimeoutExpired: proc.kill()
