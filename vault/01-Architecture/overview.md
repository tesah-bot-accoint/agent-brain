---
type: architecture
tags: [agent-brain, architecture]
---

# Architecture overview

A modern coding-agent runtime (Claude Code, GitHub Copilot's agent mode, and
similar tools converge on this same shape) is composed of four layers that
compose independently:

## The four layers

1. **Model** — the LLM itself. Decides *what* to do; has no direct access to
   your machine, mailbox, or repo.
2. **Tools / MCP servers** — the *capabilities* the model can call. [[../02-MCP-Servers/overview|MCP
   (Model Context Protocol)]] is the standard way to expose a capability
   (search a mailbox, query a database, call an API) as a typed tool the
   model can invoke. A tool is just a function with a schema; the model
   decides when to call it, the runtime executes it and returns the result.
3. **Hooks** — deterministic code the *runtime* (not the model) executes at
   fixed points in the agent's lifecycle (before/after a tool call, at
   session start, etc.). See [[../03-Hooks/overview]]. Hooks are how you build
   guardrails that don't depend on the model choosing to follow instructions
   — e.g. this project's authorization gate.
4. **Skills / agents** — packaged, reusable instructions ([[../04-Skills/overview]])
   and, for larger tasks, separate model instances with their own context
   window and tool access ([[../05-Agents/overview]]) that a parent agent can
   delegate to.

## Why this matters for `agent-brain-triage`

This project deliberately does **not** rely on the model "remembering" to
check authorization before touching a real mailbox — see
`src/agent_brain_triage/authorization.py`. That check is plain Python,
executed by the CLI itself before any Graph call is made. It plays the same
role a `PreToolUse` hook plays in an agent runtime: a deterministic gate the
model can't reason its way around, because it isn't the model's decision to
make.

## Related

- [[../02-MCP-Servers/overview]]
- [[../03-Hooks/overview]]
- [[../06-Governance/gov-email-ai-considerations]]
