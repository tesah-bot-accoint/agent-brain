# Hooks

Empty — planning placeholder.

Claude Code hooks are deterministic shell commands the *runtime* runs at
fixed lifecycle points (`SessionStart`, `PreToolUse`, `PostToolUse`, etc.),
regardless of what the model decides. They're configured in
`.claude/settings.json` under a `hooks` key; the scripts they invoke
typically live in this folder.

## Candidate hook for this project

`authorization.check_live_authorization` (in
`src/agent_brain_triage/authorization.py`) already plays this role
conceptually — see `vault/03-Hooks/overview.md` — but today it's enforced
as a plain function call inside `cli.py`, not a real hook. Promoting it to
an actual `PreToolUse` hook would mean: a script here that inspects a
proposed Bash/tool call for anything that would reach a live Graph
endpoint, and blocks it unless the same `AUTHORIZATION.md` +
`AGENCY_AUTHORIZED` conditions are met — enforced at the *agent-runtime*
level in addition to the application level, so even an agent session
acting on this repo (not just the CLI) can't bypass the gate.

Not built yet. When it is, name scripts by the event they hook
(`pre-tool-use-check-live-mode.sh`), keep them small, and wire them in
`.claude/settings.json`.
