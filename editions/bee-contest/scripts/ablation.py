from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

EDITION = Path(__file__).resolve().parents[1]
ROOT = EDITION.parents[1]
sys.path[:0] = [str(EDITION), str(ROOT)]
from core import analyze
from contest_common.openai_responses import ModelUnavailable, live_model_available, structured_response

CASES = [
    {"claim": "One passing run proves the agent is ready for every repository.", "evidence": "One tuned repository passed once.", "expected": {"scope_gap", "measurement_gap"}},
    {"claim": "The migration caused conversion to rise.", "evidence": "Conversion rose after launch; no control or seasonality comparison exists.", "expected": {"causal_leap"}},
    {"claim": "The feature is private and stores no data.", "evidence": "The UI says private. Server storage and logs were not inspected.", "expected": {"missing_evidence"}},
    {"claim": "The endpoint is unreachable from the internet.", "evidence": "A public probe returned HTTP 200.", "expected": {"contradiction"}},
]


def boring_baseline(claim: str, evidence: str) -> dict:
    text = (claim + " " + evidence).lower()
    wounds = []
    if any(word in text for word in ("every", "always", "ready")):
        wounds.append({"wound_type": "scope_gap", "reality_test": "Run more examples."})
    if any(word in text for word in ("caused", "because")):
        wounds.append({"wound_type": "causal_leap", "reality_test": "Compare another period."})
    return {"wounds": wounds}


def score(output: dict, expected: set[str]) -> dict:
    found = {w.get("wound_type") for w in output.get("wounds", [])}
    tests = [w.get("reality_test", "") for w in output.get("wounds", [])]
    return {"category_recall": len(found & expected) / len(expected),
            "specific_test_rate": sum(len(t.split()) >= 12 for t in tests) / max(1, len(expected)),
            "found": sorted(x for x in found if x)}


def main() -> int:
    parser = argparse.ArgumentParser(); parser.add_argument("--baseline-only", action="store_true"); args = parser.parse_args()
    baseline = [score(boring_baseline(c["claim"], c["evidence"]), c["expected"]) for c in CASES]
    result = {"op": "bee.ablation", "ok": True, "baseline": baseline,
              "baseline_mean_recall": sum(x["category_recall"] for x in baseline) / len(baseline)}
    if args.baseline_only:
        result.update({"live": None, "claim_status": "baseline_observed_live_unrun", "next": "run_without_--baseline-only_with_OPENAI_API_KEY"})
        print(json.dumps(result, sort_keys=True)); return 0
    if not live_model_available():
        result.update({"ok": False, "live": None, "errors": ["openai_api_key_missing"],
                       "claim_status": "inconclusive_live_ablation_unrun", "next": "set_OPENAI_API_KEY"})
        print(json.dumps(result, sort_keys=True)); return 2
    live=[]
    for case in CASES:
        compiled=analyze(case["claim"],case["evidence"],model_call=structured_response)
        live.append(score(compiled["analysis"],case["expected"]))
    result.update({"live":live,"live_mean_recall":sum(x["category_recall"] for x in live)/len(live),
                   "claim_status":"observed_comparison_not_generalized"})
    print(json.dumps(result,sort_keys=True)); return 0


if __name__ == "__main__": raise SystemExit(main())
