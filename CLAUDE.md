# agent-brain — Claude Code guidelines

Repo-wide instructions, automatically loaded by Claude Code. Kept short —
the vault (`vault/01-Architecture/`) carries the fuller conceptual
picture; this file is what an agent needs on every turn.

## Non-negotiables

- `src/agent_brain_triage/graph_client.py`'s `GRAPH_SCOPES` stays
  `["Mail.Read"]`. Never widen it.
- `cli.py`'s default is `--dry-run`. `--live` must always route through
  `authorization.check_live_authorization` first.
- Never touch `AUTHORIZATION.md`'s content except when a human explicitly
  asks you to record their agency's sign-off.

## Environment

- `uv`-managed. `uv sync --all-groups`, `uv run pytest -q`, `uv run ruff
  check .`, `uv run mypy src`.
- Tests are offline only — no real network calls, `SyntheticGraphClient`
  or mocks for anything Graph-shaped.

## Conventions

- Google-style docstrings (`Args:`/`Returns:`/`Raises:`), types in the
  signature not the docstring.
- No bare `except:`; use a `msg` variable for raised exceptions (see
  `authorization.py`, `auth.py` for the pattern).
- Vault notes under `vault/06-Governance/` are curated summaries with
  citations — never paste in a source's actual text.

## Where things live

See `vault/00-Index.md` for the full map: `.claude/agents/` (Claude Code
subagents), `.github/agents/` (the same subagents ported for Copilot),
`vault/` (this knowledge base), `src/agent_brain_triage/` (the tool),
`tests/`.
