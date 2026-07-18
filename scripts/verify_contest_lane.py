#!/usr/bin/env python3
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def run(name: str, argv: list[str]) -> dict:
    completed = subprocess.run(argv, cwd=ROOT, text=True, capture_output=True)
    return {
        "name": name,
        "command": argv,
        "exit_code": completed.returncode,
        "stdout": completed.stdout.strip()[-1200:],
        "stderr": completed.stderr.strip()[-1200:],
        "ok": completed.returncode == 0,
    }


def release_candidates(root: Path) -> list[Path]:
    completed = subprocess.run(
        ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
        cwd=root,
        capture_output=True,
        check=True,
    )
    return [root / value.decode("utf-8") for value in completed.stdout.split(b"\0") if value]


def secret_scan(root: Path = ROOT) -> dict:
    patterns = {
        "openai_key": re.compile(r"\bsk-(?:proj-)?[A-Za-z0-9_-]{20,}\b"),
        "github_token": re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}\b"),
        "supabase_secret": re.compile(r"\bsb_secret_[A-Za-z0-9]{20,}\b"),
        "private_key": re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    }
    findings = []
    scanned = 0
    try:
        candidates = release_candidates(root)
    except subprocess.CalledProcessError:
        return {"name": "secret_scan", "ok": False, "files_scanned": 0,
                "findings": [{"kind": "scanner_error", "path": "."}]}
    for path in candidates:
        if not path.is_file():
            continue
        if path.suffix.lower() in {".png", ".jpg", ".jpeg", ".wav", ".mp3", ".mp4", ".bin", ".onnx"}:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        scanned += 1
        for kind, pattern in patterns.items():
            if pattern.search(text):
                findings.append({"kind": kind, "path": str(path.relative_to(root))})
    return {"name": "secret_scan", "ok": not findings, "files_scanned": scanned, "findings": findings}


def boundary_scan() -> dict:
    code_files = list(ROOT.glob("contest_common/*.py")) + list(ROOT.glob("editions/**/*.py"))
    forbidden = []
    for path in code_files:
        text = path.read_text(encoding="utf-8")
        for needle in ("/Users/saulgood/trust-fund-baby/", "from honey", "from tfb", "import honey", "import tfb"):
            if needle in text:
                forbidden.append({"path": str(path.relative_to(ROOT)), "needle": needle})
    return {"name": "production_import_boundary", "ok": not forbidden, "files_scanned": len(code_files), "findings": forbidden}


def live_bee_receipts(root: Path = ROOT) -> dict:
    evidence = root / "docs" / "evidence"
    ablation_path = evidence / "BEE_LIVE_ABLATION_20260718.json"
    claim_path = evidence / "BEE_LIVE_CLAIM_RECEIPT_20260718.json"
    errors = []

    def load(path: Path, missing: str) -> dict:
        if not path.is_file():
            errors.append(missing)
            return {}
        try:
            value = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            errors.append(f"{missing.removesuffix('_missing')}_invalid_json")
            return {}
        return value if isinstance(value, dict) else {}

    ablation = load(ablation_path, "live_ablation_receipt_missing")
    claim = load(claim_path, "live_claim_receipt_missing")
    if ablation and not (
        ablation.get("op") == "bee.ablation"
        and ablation.get("ok") is True
        and ablation.get("model") == "gpt-5.6-sol"
        and ablation.get("claim_status") == "observed_comparison_not_generalized"
    ):
        errors.append("live_ablation_receipt_contract_failed")
    if claim and not (
        claim.get("op") == "bee.claim_hunt"
        and claim.get("ok") is True
        and claim.get("model") == "gpt-5.6-sol"
        and claim.get("kill_test", {}).get("outcome") == "survived"
    ):
        errors.append("live_claim_receipt_contract_failed")
    return {
        "name": "bee_live_receipts",
        "ok": not errors,
        "errors": errors,
        "metrics": {"receipts_expected": 2, "receipts_valid": 2 - len(errors)},
    }


def main() -> int:
    live_receipts = live_bee_receipts()
    checks = [
        run("shared_tests", [sys.executable, "-m", "pytest", "-q", "tests"]),
        run("bee_tests", [sys.executable, "-m", "pytest", "-q", "editions/bee-contest/tests"]),
        run("garage_tests", [sys.executable, "-m", "pytest", "-q", "editions/agent-garage-contest/tests"]),
        run("bee_judge", [sys.executable, "editions/bee-contest/scripts/judge_test.py"]),
        run("garage_judge", [sys.executable, "editions/agent-garage-contest/scripts/judge_test.py"]),
        run("bee_baseline", [sys.executable, "editions/bee-contest/scripts/ablation.py", "--baseline-only"]),
        run("garage_baseline", [sys.executable, "editions/agent-garage-contest/scripts/ablation.py", "--baseline-only"]),
        live_receipts,
        secret_scan(),
        boundary_scan(),
    ]
    ok = all(check["ok"] for check in checks)
    payload = {
        "op": "contest_lane.verify",
        "ok": ok,
        "actions": [check["name"] for check in checks if check["ok"]],
        "skips": [] if live_receipts["ok"] else ["live_gpt_5_6_unrun"],
        "errors": [check["name"] for check in checks if not check["ok"]],
        "metrics": {"checks": len(checks), "passed": sum(1 for check in checks if check["ok"])},
        "checks": checks,
        "next": "publish_public_artifacts" if live_receipts["ok"] else "record_kill_tested_live_receipts",
    }
    print(json.dumps(payload, indent=2))
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
