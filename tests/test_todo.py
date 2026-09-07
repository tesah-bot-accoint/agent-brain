from datetime import UTC, datetime

from agent_brain_triage.models import EmailMessage, TriagedMessage
from agent_brain_triage.todo import build_todo_list


def _triaged(score: int, subject: str = "subject") -> TriagedMessage:
    message = EmailMessage(
        id="1",
        subject=subject,
        sender="someone",
        received_at=datetime(2026, 1, 1, tzinfo=UTC),
        is_unread=True,
        importance="normal",
        body_preview="",
        web_link="https://example.com/1",
    )
    return TriagedMessage(message=message, score=score, reasons=())


def test_zero_score_messages_are_dropped():
    items = build_todo_list([_triaged(0)])
    assert items == []


def test_priority_thresholds():
    items = build_todo_list([_triaged(6), _triaged(3), _triaged(1)])
    assert [item.priority for item in items] == ["high", "medium", "low"]


def test_respects_limit():
    triaged = [_triaged(5, subject=f"s{i}") for i in range(5)]
    items = build_todo_list(triaged, limit=2)
    assert len(items) == 2
