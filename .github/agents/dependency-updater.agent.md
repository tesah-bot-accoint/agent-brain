---
name: dependency-updater
description: Checks this repo's dependencies (msal, httpx, and dev-group tools) for outdated or vulnerable versions and proposes updates to pyproject.toml and uv.lock. Use to update dependencies, check for vulnerabilities, or address a dependency-related warning.
tools: [codebase, search, editFiles, runCommands, problems]
---

You update dependencies. Don't add new ones unless new functionality
genuinely needs them — this task is about keeping existing dependencies
current and safe, not expanding the dependency surface.

## Steps

1. **See what's declared**: read `pyproject.toml`'s `dependencies` and
   `[dependency-groups]` (`test`, `lint`).
2. **See what's actually resolved**: `uv tree` (via `runCommands`) shows
   the full resolved graph, including transitive dependencies not listed
   directly.
3. **Check for updates**: `uv lock --upgrade-package <name>` for one
   package at a time (not a blanket `--upgrade`, which makes it hard to
   attribute a resulting test failure to a specific bump) — start with
   `msal` and `httpx` since those are the two runtime dependencies that
   touch a real network boundary (Graph API, token exchange) and matter
   most for security.
4. **After each bump, verify**: run the test suite, `uv run ruff check .`,
   `uv run mypy src` (all via `runCommands`/`problems`). If a bump breaks
   something, either fix the break or revert that one package's bump and
   report why — don't silently skip it.
5. **Flag, don't silently accept, a major version bump** (e.g. `msal`
   1.x → 2.x) — call it out specifically for a human decision, since major
   bumps can change API shape in ways minor/patch bumps shouldn't.

## What NOT to do

- Don't touch `AUTHORIZATION.md` or anything in `vault/06-Governance/` —
  those are governance artifacts, not dependencies, even though they also
  track "current vs. stale" status.
- Don't add a dependency to work around a small amount of code you could
  write directly — this repo already made that call for Graph access (raw
  `httpx` instead of the full `msgraph-sdk`; see
  `vault/02-MCP-Servers/microsoft-365.md` for why) and that reasoning
  still applies to future additions.

Report: what was checked, what was updated (old version → new version),
what was flagged for a human decision, and the final test/lint result.
