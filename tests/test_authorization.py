from pathlib import Path

import pytest

from agent_brain_triage.authorization import NotAuthorizedError, check_live_authorization

FILLED_DOCUMENT = """\
Agency name: Example Agency

Approver name: Jane Doe

Approval date: 2026-09-07

Scope approved: read-only inbox triage

Data handling boundary confirmation: confirmed, stays on-agency
"""

UNFILLED_DOCUMENT = """\
Agency name: _(unfilled)_

Approver name: _(unfilled)_

Approval date: _(unfilled)_

Scope approved: _(unfilled)_

Data handling boundary confirmation: _(unfilled)_
"""


def test_refuses_when_env_var_not_set(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    monkeypatch.delenv("AGENCY_AUTHORIZED", raising=False)
    path = tmp_path / "AUTHORIZATION.md"
    path.write_text(FILLED_DOCUMENT, encoding="utf-8")
    with pytest.raises(NotAuthorizedError, match="AGENCY_AUTHORIZED"):
        check_live_authorization(path)


def test_refuses_when_file_missing(monkeypatch: pytest.MonkeyPatch, tmp_path: Path):
    monkeypatch.setenv("AGENCY_AUTHORIZED", "true")
    missing_path = tmp_path / "does-not-exist.md"
    with pytest.raises(NotAuthorizedError, match="does not exist"):
        check_live_authorization(missing_path)


def test_refuses_when_fields_unfilled(monkeypatch: pytest.MonkeyPatch, tmp_path: Path):
    monkeypatch.setenv("AGENCY_AUTHORIZED", "true")
    path = tmp_path / "AUTHORIZATION.md"
    path.write_text(UNFILLED_DOCUMENT, encoding="utf-8")
    with pytest.raises(NotAuthorizedError, match="missing required field"):
        check_live_authorization(path)


def test_passes_when_env_var_set_and_all_fields_filled(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
):
    monkeypatch.setenv("AGENCY_AUTHORIZED", "true")
    path = tmp_path / "AUTHORIZATION.md"
    path.write_text(FILLED_DOCUMENT, encoding="utf-8")
    check_live_authorization(path)  # should not raise


def test_the_actual_shipped_authorization_template_is_unfilled_by_default(
    monkeypatch: pytest.MonkeyPatch,
):
    """Guards against ever accidentally shipping a pre-filled AUTHORIZATION.md."""
    monkeypatch.setenv("AGENCY_AUTHORIZED", "true")
    repo_root = Path(__file__).resolve().parents[1]
    shipped_path = repo_root / "AUTHORIZATION.md"
    with pytest.raises(NotAuthorizedError, match="missing required field"):
        check_live_authorization(shipped_path)
