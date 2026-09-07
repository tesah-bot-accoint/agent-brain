---
type: agents-overview
tags: [agent-brain, agents]
---

# Agents (subagents / orchestration)

For tasks too large or too parallelizable for a single model context, an
orchestrating agent can delegate to subagents — separate model instances
with their own context window and, often, a narrower tool set scoped to
their sub-task. Common patterns:

- **Research delegation** — a broad, open-ended question gets handed to a
  read-only subagent so the main conversation's context isn't spent on
  intermediate search results.
- **Parallel fan-out** — independent sub-questions run concurrently, then
  get synthesized by the orchestrator.
- **Scoped tool access** — a subagent given only the tools its sub-task
  needs is a safety property, not just a convenience: it can't take actions
  outside its assigned scope even if it "wanted" to.

## Why `agent-brain-triage` doesn't need subagents (yet)

The triage pipeline (`graph_client` → `triage` → `todo` → `output`) is a
short, linear, single-purpose flow — there's no independent sub-question to
parallelize and no context-window pressure that would justify delegating
part of it. If this project grows (e.g. adding calendar triage alongside
mail, or summarizing long threads before scoring them), that's a natural
point to reconsider: a "summarize this thread" step could reasonably become
a bounded subagent call with read-only mailbox access instead of being
inlined into `triage.py`.

## Related

- [[../01-Architecture/overview]]
- [[../04-Skills/overview]]
