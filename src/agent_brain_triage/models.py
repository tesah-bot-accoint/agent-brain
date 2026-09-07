"""Data models shared across the triage pipeline."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class EmailMessage:
    """A single inbox message as read from Microsoft Graph (or synthetic data).

    Args:
        id: Graph message id (or a synthetic id in dry-run mode).
        subject: Message subject line.
        sender: Display name or address of the sender.
        received_at: When the message was received.
        is_unread: Whether the message is currently unread.
        importance: Graph's importance flag (`low`, `normal`, `high`).
        body_preview: Short plain-text preview of the message body.
        web_link: A link back to the message in Outlook web/desktop.
    """

    id: str
    subject: str
    sender: str
    received_at: datetime
    is_unread: bool
    importance: str
    body_preview: str
    web_link: str


@dataclass(frozen=True)
class TriagedMessage:
    """An `EmailMessage` annotated with a triage priority score.

    Args:
        message: The underlying message.
        score: Higher means more urgent; used only to sort/select messages.
        reasons: Short human-readable reasons the score was assigned.
    """

    message: EmailMessage
    score: int
    reasons: tuple[str, ...]


@dataclass(frozen=True)
class TodoItem:
    """A single high-level to-do list entry derived from triaged mail.

    Args:
        title: Short, actionable description.
        priority: One of `high`, `medium`, `low`.
        source_subject: Subject of the originating message.
        source_link: Link back to the originating message.
    """

    title: str
    priority: str
    source_subject: str
    source_link: str
