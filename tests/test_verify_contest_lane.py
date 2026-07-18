from __future__ import annotations

import subprocess
from pathlib import Path

from scripts.verify_contest_lane import secret_scan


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
