"""Reduce triaged messages into a short, high-level to-do list."""

from __future__ import annotations

from .models import TodoItem, TriagedMessage

_HIGH_THRESHOLD = 4
_MEDIUM_THRESHOLD = 2


def _priority_for(score: int) -> str:
    if score >= _HIGH_THRESHOLD:
        return "high"
    if score >= _MEDIUM_THRESHOLD:
        return "medium"
    return "low"


def build_todo_list(triaged: list[TriagedMessage], limit: int = 10) -> list[TodoItem]:
    """Build a bounded, high-level to-do list from triaged messages.

    Args:
        triaged: Messages already scored by `agent_brain_triage.triage`.
        limit: Maximum number of to-do items to produce.

    Returns:
        Up to `limit` `TodoItem`s, most urgent first. Messages that scored
        zero (no urgency signal at all) are dropped rather than padded in.
    """
    items: list[TodoItem] = []
    for entry in triaged:
        if entry.score == 0:
            continue
        items.append(
            TodoItem(
                title=f"Review: {entry.message.subject}",
                priority=_priority_for(entry.score),
                source_subject=entry.message.subject,
                source_link=entry.message.web_link,
            )
        )
        if len(items) >= limit:
            break
    return items
