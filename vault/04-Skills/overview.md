---
type: skills-overview
tags: [agent-brain, skills]
---

# Skills

A skill is a packaged, named set of instructions (and sometimes bundled
scripts/resources) for a recurring kind of task — a reusable prompt with a
trigger condition, rather than a one-off instruction typed fresh each time.
The point of a skill is consistency: the same review checklist, the same
deploy steps, the same report format, every time it's invoked, instead of
being re-derived (and potentially re-drifted) turn by turn.

## How this project could become a skill

If inbox triage becomes something invoked often ("triage my inbox", "give
me today's list"), it's a good candidate to wrap as a skill: a short
trigger description, a pointer to `agent-brain-triage run`, and any
project-specific conventions (e.g. always check `--dry-run` output before
suggesting `--live`). That's a later step, not part of this initial
scaffold — noted here so the vault reflects the natural next step in this
project's own maturity, not just the current state.

## Related

- [[../01-Architecture/overview]]
- [[../05-Agents/overview]]
