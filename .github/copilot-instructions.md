# agent-brain — Copilot custom instructions

Short and pointer-first on purpose — Copilot injects this into every
request, so length costs signal. Full context: `CLAUDE.md` at repo root
(same guidelines, written for Claude Code) and `vault/00-Index.md`.

## Non-negotiables

- `graph_client.GRAPH_SCOPES` stays `["Mail.Read"]`. Never widen it.
- `cli.py`'s default is `--dry-run`. `--live` must always route through
  `authorization.check_live_authorization` first.
- Never edit `AUTHORIZATION.md`'s content except to record an explicit,
  human-provided agency sign-off.

## Environment

`uv`-managed: `uv sync --all-groups`, `uv run pytest -q`, `uv run ruff
check .`, `uv run mypy src`. Tests are offline only.

## See also

- `.github/agents/` — task-specific custom agents (code review, tests,
  security, etc.) with their own scoped tool access.
- `.github/instructions/` — path-scoped instructions (currently empty;
  see its README for the planned first one).
