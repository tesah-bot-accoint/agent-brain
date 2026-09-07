from datetime import UTC, datetime

from agent_brain_triage.models import EmailMessage
from agent_brain_triage.triage import score_message, triage_messages


def _message(**overrides: object) -> EmailMessage:
    defaults: dict = {
        "id": "1",
        "subject": "hello",
        "sender": "someone",
        "received_at": datetime(2026, 1, 1, tzinfo=UTC),
        "is_unread": False,
        "importance": "normal",
        "body_preview": "",
        "web_link": "https://example.com/1",
    }
    defaults.update(overrides)
    return EmailMessage(**defaults)


def test_unread_high_importance_urgent_keyword_scores_highest():
    urgent = _message(
        subject="ACTION REQUIRED: renew badge",
        is_unread=True,
        importance="high",
    )
    scored = score_message(urgent)
    assert scored.score == 1 + 3 + 2
    assert "unread" in scored.reasons
    assert "marked high importance" in scored.reasons


def test_read_low_importance_newsletter_scores_zero():
    newsletter = _message(subject="Weekly roundup", is_unread=False, importance="low")
    scored = score_message(newsletter)
    assert scored.score == 0
    assert scored.reasons == ()


def test_triage_messages_sorts_most_urgent_first():
    low = _message(id="low", subject="fyi", is_unread=False)
    high = _message(id="high", subject="urgent: please review", is_unread=True, importance="high")
    triaged = triage_messages([low, high])
    assert [t.message.id for t in triaged] == ["high", "low"]


def test_triage_messages_breaks_ties_by_recency():
    older = _message(
        id="older",
        is_unread=True,
        received_at=datetime(2026, 1, 1, tzinfo=UTC),
    )
    newer = _message(
        id="newer",
        is_unread=True,
        received_at=datetime(2026, 1, 2, tzinfo=UTC),
    )
    triaged = triage_messages([older, newer])
    assert [t.message.id for t in triaged] == ["newer", "older"]
