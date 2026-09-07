---
type: hooks-overview
tags: [agent-brain, hooks]
---

# Hooks

Hooks are code the agent *runtime* executes at fixed lifecycle points,
regardless of what the model decides to do. Common lifecycle points across
agent runtimes:

- **Session/run start** — set up environment, load context.
- **Pre-tool-use** — runs before a tool call executes; can inspect the
  proposed call and block it outright (e.g. deny a write to a protected
  path, or — the pattern this project follows — refuse a live mailbox call
  unless an authorization check passes).
- **Post-tool-use** — runs after a tool call returns; useful for logging,
  redaction, or transforming output before the model sees it.
- **Session/run end** — cleanup, summarization.

## Why hooks matter more than prompt instructions for safety-critical checks

An instruction in a system prompt ("don't touch the mailbox without
authorization") is advisory — a sufficiently unusual conversation can talk
the model out of following it. A hook, or equivalently a plain code check
the model has no way to bypass, is not advisory — it runs whether or not
the model "remembers" to ask, and it can't be argued with.

This project's `agent_brain_triage.authorization.check_live_authorization`
is architecturally a hook, even though it's implemented as a regular
function call inside `cli.py` rather than through a runtime's formal hook
system: it runs unconditionally before any live Graph call, and its default
(unauthorized) state is the safe one.

## Related

- [[../01-Architecture/overview]]
- `../../src/agent_brain_triage/authorization.py`
