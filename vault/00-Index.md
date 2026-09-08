---
type: moc
tags: [agent-brain, index]
---

# Agent-Brain — index

This vault documents the architecture this project's Python code is built
on: how agents, MCP servers, hooks, and skills fit together, plus the
governance references this specific inbox-triage project has to answer to.
Obsidian only *displays* these notes — it doesn't execute anything. The
actual Microsoft Graph calls live in `src/agent_brain_triage/`, not here.

## Sections

- [[01-Architecture/overview|Architecture overview]] — how the pieces compose
- MCP servers
  - [[02-MCP-Servers/overview|MCP servers overview]]
  - [[02-MCP-Servers/microsoft-365|Microsoft 365 / Outlook]]
  - [[02-MCP-Servers/github|GitHub]]
- [[03-Hooks/overview|Hooks]] — lifecycle events and how this project's
  authorization gate mirrors a hook
- [[04-Skills/overview|Skills]] — packaged, reusable task instructions
- [[05-Agents/overview|Agents]] — subagent/orchestration patterns
- Governance (vetted external references — see each note's frontmatter for
  source, publisher, and date retrieved)
  - [[06-Governance/nist-ai-rmf|NIST AI RMF 1.0]]
  - [[06-Governance/nist-ssdf|NIST SSDF (SP 800-218)]]
  - [[06-Governance/owasp-llm-top-10|OWASP Top 10 for LLM Applications]]
  - [[06-Governance/cisa-secure-by-design|CISA Secure by Design]]
  - [[06-Governance/gov-email-ai-considerations|AI agents + government email — what to check before authorizing]]
- [[07-Projects/Inbox-Triage/overview|Inbox-Triage project]] — this
  project's own notes; generated `TODO-*.md` notes land in this folder too
- [[07-Projects/Role-Agent-Library/overview|Role-Agent Library]] — a
  role-based agent template for an enterprise payment application's
  Support and Enhancements teams (not something that runs on
  `agent-brain` itself)

## Where to start

If you're deciding whether to authorize live mailbox access, read
[[06-Governance/gov-email-ai-considerations]] and `../AUTHORIZATION.md`
(the actual sign-off file lives at the repo root, outside the vault, since
it's a governance artifact for the whole project, not vault content).
