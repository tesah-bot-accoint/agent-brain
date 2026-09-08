"""Command-line entrypoint.

`--dry-run` (default) never touches a network or a real mailbox. `--live`
is refused unless `agent_brain_triage.authorization.check_live_authorization`
passes — see AUTHORIZATION.md.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .authorization import NotAuthorizedError, check_live_authorization
from .graph_client import GraphClient, SyntheticGraphClient
from .output import open_file, write_todo_note
from .todo import build_todo_list
from .triage import triage_messages

DEFAULT_VAULT_DIR = Path(__file__).resolve().parents[2] / "vault"
DEFAULT_AUTHORIZATION_PATH = Path(__file__).resolve().parents[2] / "AUTHORIZATION.md"


def _build_live_client() -> GraphClient:
    # Deferred imports: --dry-run must work with zero Graph/MSAL setup.
    from .auth import get_access_token
    from .graph_client import GraphMailClient

    token = get_access_token()
    return GraphMailClient(token)


def run(
    *,
    live: bool,
    vault_dir: Path,
    authorization_path: Path,
    top: int,
    open_note: bool,
) -> Path:
    """Run one triage pass and write the resulting to-do note.

    Args:
        live: If True, use the real Graph client (gated by authorization).
            If False, use synthetic sample data.
        vault_dir: Root of the Obsidian vault.
        authorization_path: Path to AUTHORIZATION.md.
        top: Maximum number of inbox messages to fetch.
        open_note: Whether to auto-open the generated note.

    Returns:
        Path to the generated to-do note.

    Raises:
        NotAuthorizedError: If `live` is True and the authorization gate
            (see `authorization.check_live_authorization`) is not satisfied.
    """
    client: GraphClient
    if live:
        check_live_authorization(authorization_path)
        client = _build_live_client()
    else:
        client = SyntheticGraphClient()

    messages = client.fetch_inbox_messages(top=top)
    triaged = triage_messages(messages)
    items = build_todo_list(triaged)
    note_path = write_todo_note(items, vault_dir)

    if open_note:
        open_file(note_path)

    return note_path


def main(argv: list[str] | None = None) -> int:
    """CLI entrypoint. Returns a process exit code."""
    parser = argparse.ArgumentParser(prog="agent-brain-triage")
    subparsers = parser.add_subparsers(dest="command", required=True)

    run_parser = subparsers.add_parser("run", help="Triage the inbox and write a to-do note.")
    # --dry-run and --live are mutually exclusive, but only args.live is
    # actually read below: --dry-run exists purely so callers/scripts can
    # pass it explicitly for clarity, since it's already the default. Never
    # branch on args.dry_run instead of args.live — the two are each
    # other's exact negation by construction (the mutually-exclusive
    # group's default only fires when neither flag is given), so adding a
    # second live/dry-run source of truth would just create a place for
    # them to drift out of sync.
    mode = run_parser.add_mutually_exclusive_group()
    mode.add_argument(
        "--dry-run",
        action="store_true",
        default=True,
        help="Use synthetic sample data; no network access. Default.",
    )
    mode.add_argument(
        "--live",
        action="store_true",
        help="Use a real mailbox via Microsoft Graph. Requires AUTHORIZATION.md "
        "to be filled in and AGENCY_AUTHORIZED=true.",
    )
    run_parser.add_argument(
        "--vault-dir",
        type=Path,
        default=DEFAULT_VAULT_DIR,
        help="Obsidian vault root to write the to-do note into.",
    )
    run_parser.add_argument(
        "--authorization-path",
        type=Path,
        default=DEFAULT_AUTHORIZATION_PATH,
        help="Path to AUTHORIZATION.md.",
    )
    run_parser.add_argument("--top", type=int, default=25, help="Max inbox messages to fetch.")
    run_parser.add_argument(
        "--no-open",
        action="store_true",
        help="Don't auto-open the generated note.",
    )

    args = parser.parse_args(argv)

    if args.command == "run":
        try:
            note_path = run(
                live=args.live,
                vault_dir=args.vault_dir,
                authorization_path=args.authorization_path,
                top=args.top,
                open_note=not args.no_open,
            )
        except NotAuthorizedError as exc:
            print(f"Refusing to run in --live mode: {exc}", file=sys.stderr)
            return 1
        print(f"Wrote {note_path}")
        return 0

    return 1


if __name__ == "__main__":
    raise SystemExit(main())
