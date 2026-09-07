---
type: project
tags: [agent-brain, inbox-triage]
---

# Inbox-Triage project

The first concrete capability built on this vault's architecture: read an
Outlook inbox, score messages for urgency, and write a short markdown
to-do note into this folder.

- **Status:** design/scaffold complete, dry-run functional, live mode
  gated behind `../../AUTHORIZATION.md` (unfilled — no agency sign-off yet).
- **Code:** `../../src/agent_brain_triage/`
- **Governance basis:** [[../../06-Governance/gov-email-ai-considerations]]

Generated to-do notes (`TODO-<date>.md`) are written into this same folder
by `agent_brain_triage.output.write_todo_note` — they aren't tracked here
manually.

## Related

- [[../../01-Architecture/overview]]
- [[../../02-MCP-Servers/microsoft-365]]
