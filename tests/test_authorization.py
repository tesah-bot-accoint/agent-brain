from pathlib import Path

import pytest

from agent_brain_triage.authorization import (
    REQUIRED_FIELDS,
    NotAuthorizedError,
    _field_is_filled,
    check_live_authorization,
)

FILLED_DOCUMENT = """\
Agency name: Example Agency

Approver name: Jane Doe

Approval date: 2026-09-07

Scope approved: read-only inbox triage

Data handling boundary confirmation: confirmed, stays on-agency
"""

# Matches the real shipped AUTHORIZATION.md shape: the two longer fields
# wrap onto a second line, using the same "_(unfilled ...)_" placeholder
# convention. A regression test below (test_multiline_placeholder_...)
# exists specifically because an earlier version of _field_is_filled only
# checked up to the end of the field's first line, silently treating these
# two fields as "filled" on this exact input.
UNFILLED_DOCUMENT = """\
Agency name: _(unfilled)_

Approver name: _(unfilled)_

Approval date: _(unfilled)_

Scope approved: _(unfilled — expected: read-only inbox triage; no send,
delete, move, or write access)_

Data handling boundary confirmation: _(unfilled — expected: confirmation
that no email content is sent to any LLM/service outside the agency's
approved data boundary)_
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


def test_refuses_when_fields_unfilled_reports_every_field_by_name(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
):
    """Not just that the exception fired, but that every field is actually named."""
    monkeypatch.setenv("AGENCY_AUTHORIZED", "true")
    path = tmp_path / "AUTHORIZATION.md"
    path.write_text(UNFILLED_DOCUMENT, encoding="utf-8")
    with pytest.raises(NotAuthorizedError) as exc_info:
        check_live_authorization(path)
    message = str(exc_info.value)
    for field in REQUIRED_FIELDS:
        assert field in message, f"{field!r} missing from error message: {message!r}"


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
    with pytest.raises(NotAuthorizedError) as exc_info:
        check_live_authorization(shipped_path)
    message = str(exc_info.value)
    for field in REQUIRED_FIELDS:
        assert field in message, f"{field!r} missing from error message: {message!r}"


def test_multiline_placeholder_is_not_mistaken_for_filled(tmp_path: Path):
    """Regression test for a real bypass: a field's placeholder wrapping onto
    a second line must still be detected as unfilled, not just the part of
    it that happens to be on the first line."""
    assert _field_is_filled(UNFILLED_DOCUMENT, "Scope approved") is False
    assert (
        _field_is_filled(UNFILLED_DOCUMENT, "Data handling boundary confirmation") is False
    )


def test_partial_fill_leaving_multiline_placeholders_still_refuses(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
):
    """The exact bypass scenario: short fields filled in, but the two fields
    with wrapped placeholder text left untouched. Must still refuse."""
    monkeypatch.setenv("AGENCY_AUTHORIZED", "true")
    partially_filled = """\
Agency name: Example Agency

Approver name: Jane Doe

Approval date: 2026-09-07

Scope approved: _(unfilled — expected: read-only inbox triage; no send,
delete, move, or write access)_

Data handling boundary confirmation: _(unfilled — expected: confirmation
that no email content is sent to any LLM/service outside the agency's
approved data boundary)_
"""
    path = tmp_path / "AUTHORIZATION.md"
    path.write_text(partially_filled, encoding="utf-8")
    with pytest.raises(NotAuthorizedError) as exc_info:
        check_live_authorization(path)
    message = str(exc_info.value)
    assert "Scope approved" in message
    assert "Data handling boundary confirmation" in message
