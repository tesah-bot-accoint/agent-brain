---
type: mcp-server
tags: [agent-brain, mcp, outlook, microsoft-365]
---

# Microsoft 365 (Outlook) — two connection paths

There are two distinct ways to get this project's inbox-triage capability
working, and they trade off differently. This project's code implements
path B; path A is documented here for completeness since it's genuinely
useful for ad hoc, interactive triage.

## Path A — Claude's Microsoft 365 connector

A hosted MCP connector (found in Claude's connector directory; tools
include `outlook_email_search`, `outlook_calendar_search`,
`find_meeting_availability`, `sharepoint_search`, `chat_message_search`).

- **Pros:** no app registration to manage, works immediately once installed
  and authenticated via claude.ai connector settings, useful for asking
  Claude ad hoc questions about your inbox in a normal conversation.
- **Cons:** only usable *inside* a Claude session — there's no standalone
  service; it can't run unattended/on a schedule; the connector's own tool
  design decides how mail is queried, which this project doesn't control.
- **Status for this project:** not installed, not used by the code here.

## Path B — Standalone Microsoft Graph client (what this project uses)

`src/agent_brain_triage/graph_client.py`'s `GraphMailClient` calls
`https://graph.microsoft.com/v1.0/me/mailFolders/inbox/messages` directly
over HTTPS (via `httpx`), authenticated through `auth.py`'s MSAL
device-code flow.

- **Pros:** runs independently of any particular AI client — can be
  scheduled (cron, Task Scheduler) to run unattended and drop a fresh
  to-do note before you sit down at your desk, which is what "opens up
  once created" implies.
- **Cons:** requires an Azure AD app registration for the tenant (public/
  native client is enough for device-code flow — no client secret needed);
  more moving pieces to stand up initially.
- **Scope requested:** `Mail.Read` only (see `GRAPH_SCOPES`). No write,
  send, or delete scope is ever requested.
- **Why raw REST instead of the official `msgraph-sdk`:** the SDK's
  generated client is harder to mock cleanly in tests than a plain HTTP
  call; since this project's test suite must run with zero network access
  (see `../../tests/`), a thin `httpx` call kept the client trivially
  fake-able via the `GraphClient` protocol without pulling in the SDK's
  full object model for one endpoint.

## Governance note

Regardless of path, connecting *any* AI tool to a real government mailbox
is the decision [[../06-Governance/gov-email-ai-considerations|documented
here]] — not a decision either connector makes for you.

## Related

- [[overview]]
- [[../06-Governance/gov-email-ai-considerations]]
- `../../AUTHORIZATION.md` (repo root)
