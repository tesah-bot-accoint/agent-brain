# Prompt files

Empty — planning placeholder.

GitHub Copilot's closest analog to a Claude Code skill: a reusable,
named prompt invoked with `/name` in Copilot Chat, one file per prompt:

```
.github/prompts/
  <prompt-name>.prompt.md
```

Frontmatter typically sets `mode` (ask/edit/agent), an optional `tools`
list, and a `description`; the body is the prompt template itself, which
can take `${input}`-style placeholders.

Not built yet — same candidate as `.claude/skills/`: a `/triage.prompt.md`
wrapping `agent-brain-triage run` once that's invoked often enough to want
a fixed entry point.
