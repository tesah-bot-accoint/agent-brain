# agent-brain

An Obsidian knowledge vault plus a Python scaffold that triages an Outlook
inbox into a short, high-level to-do note. Built for a government-agency
context, so **live mailbox access is off by default and gated behind an
explicit sign-off** — see [`AUTHORIZATION.md`](./AUTHORIZATION.md).

## What's here

```
vault/                        # the Obsidian "agent-brain" — open this folder as a vault
  00-Index.md                 # start here
  01-Architecture/            # how agents, MCP, hooks, and skills fit together
  02-MCP-Servers/             # per-server reference notes (incl. Microsoft 365)
  03-Hooks/                   # hook lifecycle reference
  04-Skills/                  # skill-authoring reference
  05-Agents/                  # subagent/orchestration patterns
  06-Governance/               # vetted USA AI-governance/compliance references
  07-Projects/Inbox-Triage/   # generated to-do notes land here

src/agent_brain_triage/       # the Python package
tests/                        # pytest suite, mocked, no network calls
AUTHORIZATION.md              # the live-mode sign-off gate (unfilled by default)
.env.example                  # app-registration config template
```

## Quickstart

```bash
uv sync --group test
uv run agent-brain-triage run --dry-run
```

This writes `vault/07-Projects/Inbox-Triage/TODO-<date>.md` from **synthetic
sample data** and attempts to auto-open it. No network access, no
credentials required.

## Live mode

`agent-brain-triage run --live` connects to a real mailbox via Microsoft
Graph (`Mail.Read` only — never write, send, or delete). It **refuses to run**
until both of the following are true:

1. Every field in [`AUTHORIZATION.md`](./AUTHORIZATION.md) is filled in by
   someone with the authority to approve it.
2. `AGENCY_AUTHORIZED=true` is set in the environment.

Neither alone is sufficient. See `src/agent_brain_triage/authorization.py`
for the exact check, and `vault/06-Governance/` for the compliance
considerations this sign-off should be checked against before it's granted.

You'll also need an Azure AD app registration for your tenant (a public/
native client is sufficient for the device-code flow used here) — see
`.env.example`. Getting that app registration issued is a separate
administrative step from the `AUTHORIZATION.md` sign-off; this project
doesn't create one for you.

## Development

```bash
uv sync --all-groups
uv run pytest
uv run ruff check .
```

## Two ways to connect Outlook

See `vault/02-MCP-Servers/microsoft-365.md` for the full comparison. Short
version: this project implements a standalone Microsoft Graph client (via
MSAL) so triage can run unattended/on a schedule. Claude's own Microsoft 365
connector is a separate, interactive alternative for ad hoc use inside a
Claude session — not what this codebase uses.

## License

See [`LICENSE`](./LICENSE).
