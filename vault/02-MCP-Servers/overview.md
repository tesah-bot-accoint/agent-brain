---
type: mcp-overview
tags: [agent-brain, mcp]
---

# MCP servers — overview

MCP (Model Context Protocol) is an open protocol for exposing tools, data,
and prompts to an LLM agent over a standard interface, so any MCP-compatible
client (Claude, Copilot's agent mode, etc.) can use any MCP server without
custom integration code per pair. A server declares a set of tools (name,
description, JSON-schema input); the client's model decides when to call
one, the client executes it, the server returns a result.

Two things worth being explicit about, since this project sits right at the
boundary:

- **An MCP server is a capability, not a policy.** The Microsoft 365
  connector (see [[microsoft-365]]) can search a mailbox the moment it's
  installed and authenticated — it has no concept of "my agency hasn't
  approved this yet." Authorization has to be enforced *outside* the server,
  which is exactly what `AUTHORIZATION.md` + `authorization.py` do for this
  project's own Graph client.
- **Least privilege applies to MCP scopes the same way it applies to API
  scopes.** This project's Graph client requests `Mail.Read` only — see
  `GRAPH_SCOPES` in `src/agent_brain_triage/graph_client.py` — never
  `Mail.ReadWrite` or `Mail.Send`.

## Servers referenced by this project

- [[microsoft-365]] — Outlook/mailbox access (two connection paths compared)
- [[github]] — used to host and version this project itself

## Related

- [[../01-Architecture/overview]]
- [[../06-Governance/gov-email-ai-considerations]]
