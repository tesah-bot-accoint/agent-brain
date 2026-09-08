from pathlib import Path

import pytest

from agent_brain_triage.authorization import NotAuthorizedError
from agent_brain_triage.cli import main, run


def test_dry_run_end_to_end_writes_note_with_zero_network_access(tmp_path: Path):
    vault_dir = tmp_path / "vault"
    authorization_path = tmp_path / "AUTHORIZATION.md"  # deliberately absent

    note_path = run(
        live=False,
        vault_dir=vault_dir,
        authorization_path=authorization_path,
        top=25,
        open_note=False,
    )

    assert note_path.exists()
    content = note_path.read_text(encoding="utf-8")
    # Synthetic data includes two high-importance/action-required messages.
    assert "ACTION REQUIRED" in content or "badge access" in content


def test_live_mode_refuses_without_authorization(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    monkeypatch.delenv("AGENCY_AUTHORIZED", raising=False)
    vault_dir = tmp_path / "vault"
    authorization_path = tmp_path / "AUTHORIZATION.md"  # absent -> refused before any network call

    with pytest.raises(NotAuthorizedError):
        run(
            live=True,
            vault_dir=vault_dir,
            authorization_path=authorization_path,
            top=25,
            open_note=False,
        )
    # No note should have been written; the refusal happens before any fetch.
    assert not (vault_dir / "07-Projects").exists()


def test_main_dry_run_default_writes_note_and_exits_zero(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    """Exercises the real argparse-based entrypoint, not just run() directly."""
    vault_dir = tmp_path / "vault"
    exit_code = main(["run", "--vault-dir", str(vault_dir), "--no-open"])

    assert exit_code == 0
    note_files = list((vault_dir / "07-Projects" / "Inbox-Triage").glob("TODO-*.md"))
    assert len(note_files) == 1
    assert "Wrote" in capsys.readouterr().out


def test_main_live_without_authorization_exits_nonzero_and_reports_to_stderr(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
):
    """--live through the real CLI entrypoint must refuse cleanly, not crash."""
    monkeypatch.delenv("AGENCY_AUTHORIZED", raising=False)
    vault_dir = tmp_path / "vault"
    authorization_path = tmp_path / "AUTHORIZATION.md"  # deliberately absent

    exit_code = main(
        [
            "run",
            "--live",
            "--vault-dir",
            str(vault_dir),
            "--authorization-path",
            str(authorization_path),
            "--no-open",
        ]
    )

    assert exit_code == 1
    captured = capsys.readouterr()
    assert "Refusing to run in --live mode" in captured.err
    assert not (vault_dir / "07-Projects").exists()
