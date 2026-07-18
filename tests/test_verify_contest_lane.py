from __future__ import annotations

import subprocess
from pathlib import Path

from scripts.verify_contest_lane import live_bee_receipts, secret_scan


def run_git(root: Path, *args: str) -> None:
    subprocess.run(["git", *args], cwd=root, check=True, capture_output=True, text=True)


def test_secret_scan_checks_release_candidates_not_ignored_local_files(tmp_path: Path) -> None:
    run_git(tmp_path, "init")
    (tmp_path / ".gitignore").write_text(".env\nnode_modules/\n", encoding="utf-8")
    (tmp_path / "safe.txt").write_text("public contest text\n", encoding="utf-8")
    ignored_key = "sk-proj-" + "localignored" + ("0" * 12)
    (tmp_path / ".env").write_text(f"OPENAI_API_KEY={ignored_key}\n", encoding="utf-8")
    dependency = tmp_path / "node_modules" / "dependency"
    dependency.mkdir(parents=True)
    private_key_header = "-----BEGIN " + "PRIVATE KEY-----"
    (dependency / "fixture.pem").write_text(f"{private_key_header}\n", encoding="utf-8")
    run_git(tmp_path, "add", ".gitignore", "safe.txt")

    result = secret_scan(tmp_path)

    assert result["ok"] is True
    assert result["files_scanned"] == 2
    assert result["findings"] == []


def test_secret_scan_rejects_unignored_release_candidate(tmp_path: Path) -> None:
    run_git(tmp_path, "init")
    exposed = tmp_path / "exposed.txt"
    exposed_key = "sk-proj-" + "exposed" + ("0" * 16)
    exposed.write_text(f"{exposed_key}\n", encoding="utf-8")

    result = secret_scan(tmp_path)

    assert result["ok"] is False
    assert result["findings"] == [{"kind": "openai_key", "path": "exposed.txt"}]


def test_live_bee_receipts_require_both_scoped_observations(tmp_path: Path) -> None:
    evidence = tmp_path / "docs" / "evidence"
    evidence.mkdir(parents=True)
    (evidence / "BEE_LIVE_ABLATION_20260718.json").write_text(
        '{"op":"bee.ablation","ok":true,"model":"gpt-5.6-sol","claim_status":"observed_comparison_not_generalized"}',
        encoding="utf-8",
    )

    result = live_bee_receipts(tmp_path)

    assert result["ok"] is False
    assert "live_claim_receipt_missing" in result["errors"]


def test_live_bee_receipts_accept_kill_tested_scoped_result(tmp_path: Path) -> None:
    evidence = tmp_path / "docs" / "evidence"
    evidence.mkdir(parents=True)
    (evidence / "BEE_LIVE_ABLATION_20260718.json").write_text(
        '{"op":"bee.ablation","ok":true,"model":"gpt-5.6-sol","claim_status":"observed_comparison_not_generalized"}',
        encoding="utf-8",
    )
    (evidence / "BEE_LIVE_CLAIM_RECEIPT_20260718.json").write_text(
        '{"op":"bee.claim_hunt","ok":true,"model":"gpt-5.6-sol","kill_test":{"outcome":"survived"}}',
        encoding="utf-8",
    )

    result = live_bee_receipts(tmp_path)

    assert result["ok"] is True
    assert result["errors"] == []
