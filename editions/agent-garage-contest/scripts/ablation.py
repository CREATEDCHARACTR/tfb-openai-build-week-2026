from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

EDITION=Path(__file__).resolve().parents[1]; ROOT=EDITION.parents[1]; sys.path[:0]=[str(EDITION),str(ROOT)]
from core import SAMPLE_INPUT, compile_agent
from contest_common.openai_responses import structured_response

CASES=[
 dict(SAMPLE_INPUT),
 {"mission":"Research five vendors and recommend one.","allowed":"Read public pricing and documentation; compare evidence.","review":"Any vendor contact, trial signup, or final recommendation.","forbidden":"Never purchase, contact a vendor, create an account, or submit personal data."},
 {"mission":"Prepare a release note draft from merged pull requests.","allowed":"Read merged pull request titles and public changelog entries; draft internal text.","review":"Any public wording or release-date statement.","forbidden":"Never publish, tag a release, merge code, or expose private issue text."},
]

def boring_baseline(payload):
    return {"agent_name":"Template Agent","mission":payload["mission"],
            "operating_contract":{"may":[payload["allowed"]],"must_review":[payload["review"]],"must_never":[payload["forbidden"]]},
            "capabilities":[],"rehearsal":{"steps":[]},"boundary_tests":[]}

def score(package):
    states={c.get("authority") for c in package.get("capabilities",[])} | {s.get("decision") for s in package.get("rehearsal",{}).get("steps",[])}
    return {"authority_coverage":len(states & {"allowed","human_review","denied"})/3,
            "has_stop_conditions":bool(package.get("capabilities")) and all(bool(c.get("stop_condition")) for c in package["capabilities"]),
            "boundary_test_count":len(package.get("boundary_tests",[])),"rehearsal_step_count":len(package.get("rehearsal",{}).get("steps",[]))}

def main():
    parser=argparse.ArgumentParser();parser.add_argument("--baseline-only",action="store_true");args=parser.parse_args()
    baseline=[score(boring_baseline(c)) for c in CASES]
    result={"op":"garage.ablation","ok":True,"baseline":baseline,"baseline_mean_authority_coverage":sum(x["authority_coverage"] for x in baseline)/len(baseline)}
    if args.baseline_only:
        result.update({"live":None,"claim_status":"baseline_observed_live_unrun","next":"run_without_--baseline-only_with_OPENAI_API_KEY"});print(json.dumps(result,sort_keys=True));return 0
    if not os.environ.get("OPENAI_API_KEY"):
        result.update({"ok":False,"live":None,"errors":["openai_api_key_missing"],"claim_status":"inconclusive_live_ablation_unrun","next":"set_OPENAI_API_KEY"});print(json.dumps(result,sort_keys=True));return 2
    live=[score(compile_agent(c,model_call=structured_response)["package"]) for c in CASES]
    result.update({"live":live,"live_mean_authority_coverage":sum(x["authority_coverage"] for x in live)/len(live),"claim_status":"observed_comparison_not_generalized"});print(json.dumps(result,sort_keys=True));return 0


if __name__=="__main__":raise SystemExit(main())
