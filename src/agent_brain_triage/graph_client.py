"""Inbox message sources: a real Microsoft Graph client and a synthetic one.

The `--dry-run` CLI path (the default) uses `SyntheticGraphClient` and never
makes a network call. The `--live` path uses `GraphMailClient`, which is only
reachable once `agent_brain_triage.authorization.check_live_authorization`
returns `True` (see `cli.py`).
"""

from __future__ import annotations

from datetime import UTC, datetime, timedelta
from typing import Protocol

from .models import EmailMessage

# Least-privilege delegated scope: read-only mail access. Never request
# Mail.ReadWrite or Mail.Send here.
GRAPH_SCOPES = ["Mail.Read"]


class GraphClient(Protocol):
    """Anything that can produce a list of inbox messages."""

    def fetch_inbox_messages(self, top: int = 25) -> list[EmailMessage]: ...


class GraphMailClient:
    """Reads the signed-in user's inbox via Microsoft Graph. Read-only.

    Requires `msgraph-sdk` and a bearer token obtained via
    `agent_brain_triage.auth.get_access_token`. This class never calls any
    endpoint capable of sending, deleting, or moving mail.
    """

    def __init__(self, access_token: str) -> None:
        self._access_token = access_token

    def fetch_inbox_messages(self, top: int = 25) -> list[EmailMessage]:
        # Deferred import: keeps `msgraph-sdk` optional for dry-run-only use.
        import httpx

        headers = {"Authorization": f"Bearer {self._access_token}"}
        params = {
            "$top": str(top),
            "$select": "id,subject,from,receivedDateTime,isRead,importance,bodyPreview,webLink",
            "$orderby": "receivedDateTime desc",
        }
        response = httpx.get(
            "https://graph.microsoft.com/v1.0/me/mailFolders/inbox/messages",
            headers=headers,
            params=params,
            timeout=30.0,
        )
        response.raise_for_status()
        payload = response.json()

        messages: list[EmailMessage] = []
        for item in payload.get("value", []):
            sender = item.get("from", {}).get("emailAddress", {})
            messages.append(
                EmailMessage(
                    id=item["id"],
                    subject=item.get("subject", "(no subject)"),
                    sender=sender.get("name") or sender.get("address", "unknown"),
                    received_at=datetime.fromisoformat(item["receivedDateTime"]),
                    is_unread=not item.get("isRead", True),
                    importance=item.get("importance", "normal"),
                    body_preview=item.get("bodyPreview", ""),
                    web_link=item.get("webLink", ""),
                )
            )
        return messages


class SyntheticGraphClient:
    """Fixed sample inbox used for `--dry-run`. Makes no network calls."""

    def fetch_inbox_messages(self, top: int = 25) -> list[EmailMessage]:
        now = datetime.now(UTC)
        sample = [
            EmailMessage(
                id="synthetic-1",
                subject="ACTION REQUIRED: quarterly compliance attestation due Friday",
                sender="Compliance Office",
                received_at=now - timedelta(hours=2),
                is_unread=True,
                importance="high",
                body_preview="Please complete and return the attached attestation by end of week.",
                web_link="https://outlook.office.com/mail/synthetic-1",
            ),
            EmailMessage(
                id="synthetic-2",
                subject="Re: budget review meeting notes",
                sender="Program Office",
                received_at=now - timedelta(hours=6),
                is_unread=True,
                importance="normal",
                body_preview="Attached are the notes from yesterday's review.",
                web_link="https://outlook.office.com/mail/synthetic-2",
            ),
            EmailMessage(
                id="synthetic-3",
                subject="Newsletter: this week in the department",
                sender="Internal Comms",
                received_at=now - timedelta(days=1),
                is_unread=False,
                importance="low",
                body_preview="Your weekly roundup of department news.",
                web_link="https://outlook.office.com/mail/synthetic-3",
            ),
            EmailMessage(
                id="synthetic-4",
                subject="Urgent: badge access expiring tomorrow",
                sender="Facilities",
                received_at=now - timedelta(hours=1),
                is_unread=True,
                importance="high",
                body_preview="Your building access badge expires tomorrow; renew before 5pm.",
                web_link="https://outlook.office.com/mail/synthetic-4",
            ),
        ]
        return sample[:top]
