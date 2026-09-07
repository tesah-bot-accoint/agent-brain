"""Rule-based inbox triage. Pure functions, no I/O — easy to unit test."""

from __future__ import annotations

from .models import EmailMessage, TriagedMessage

URGENT_KEYWORDS = (
    "action required",
    "urgent",
    "due",
    "deadline",
    "expiring",
    "overdue",
)


def score_message(message: EmailMessage) -> TriagedMessage:
    """Assign a triage priority score to a single message.

    Args:
        message: The message to score.

    Returns:
        The message wrapped with a score and the reasons behind it.
    """
    score = 0
    reasons: list[str] = []

    if message.is_unread:
        score += 1
        reasons.append("unread")

    if message.importance == "high":
        score += 3
        reasons.append("marked high importance")

    subject_lower = message.subject.lower()
    body_lower = message.body_preview.lower()
    for keyword in URGENT_KEYWORDS:
        if keyword in subject_lower or keyword in body_lower:
            score += 2
            reasons.append(f"contains '{keyword}'")
            break  # one keyword hit is enough signal; avoid double-counting

    return TriagedMessage(message=message, score=score, reasons=tuple(reasons))


def triage_messages(messages: list[EmailMessage]) -> list[TriagedMessage]:
    """Score and rank a batch of messages, most urgent first.

    Args:
        messages: Inbox messages to triage.

    Returns:
        Triaged messages sorted by descending score (ties broken by most
        recently received first).
    """
    triaged = [score_message(message) for message in messages]
    triaged.sort(key=lambda t: (t.score, t.message.received_at), reverse=True)
    return triaged
