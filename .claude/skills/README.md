# Skills

Empty — planning placeholder.

A Claude Code skill is a packaged, named set of instructions (and
optionally bundled scripts/resources) for a recurring task — one folder per
skill, each containing a `SKILL.md`:

```
.claude/skills/
  <skill-name>/
    SKILL.md
```

See `vault/04-Skills/overview.md` for the concept and this project's own
candidate: wrapping `agent-brain-triage run` as a skill once inbox triage
is something invoked often enough to want a fixed trigger phrase and
conventions (e.g. "always check `--dry-run` output before suggesting
`--live`") instead of re-typing instructions each time.

Not built yet.
