"""The live-mode authorization gate.

`--live` must not run against a real mailbox until a human has filled in
AUTHORIZATION.md *and* deliberately set AGENCY_AUTHORIZED=true. Both checks
are required; neither alone is sufficient. This module has no default that
enables live mode — the safe default is always "not authorized".
"""

from __future__ import annotations

import os
import re
from pathlib import Path

REQUIRED_FIELDS = (
    "Agency name",
    "Approver name",
    "Approval date",
    "Scope approved",
    "Data handling boundary confirmation",
)


def _field_is_filled(document: str, field: str) -> bool:
    """Check whether `field: ...` in AUTHORIZATION.md has real content after it.

    A field's value may wrap onto multiple lines (as the shipped template's
    longer placeholders do); it ends at the next blank line or end of
    document, not at the next newline. The unfilled placeholder convention
    is `_(unfilled ...)_`, so a wrapped, still-unfilled value is detected by
    its prefix rather than requiring an exact match against the short form.
    """
    pattern = rf"^{re.escape(field)}:\s*(.*?)(?:\n\s*\n|\Z)"
    match = re.search(pattern, document, flags=re.MULTILINE | re.DOTALL)
    if not match:
        return False
    value = " ".join(match.group(1).split())
    return bool(value) and not value.startswith("_(unfilled")


class NotAuthorizedError(Exception):
    """Raised when --live is requested but the authorization gate is not satisfied."""


def check_live_authorization(authorization_path: Path) -> None:
    """Verify the live-mode authorization gate, raising if it's not satisfied.

    Args:
        authorization_path: Path to this project's AUTHORIZATION.md.

    Raises:
        NotAuthorizedError: If AGENCY_AUTHORIZED is not "true", the file is
            missing, or any required field in it is unfilled.
    """
    if os.environ.get("AGENCY_AUTHORIZED", "").lower() != "true":
        msg = (
            "Live mode is not authorized: AGENCY_AUTHORIZED env var is not set to "
            "'true'. This is the default, safe state — set it only after your "
            "agency has signed off (see AUTHORIZATION.md)."
        )
        raise NotAuthorizedError(msg)

    if not authorization_path.exists():
        msg = f"Live mode is not authorized: {authorization_path} does not exist."
        raise NotAuthorizedError(msg)

    document = authorization_path.read_text(encoding="utf-8")
    missing = [field for field in REQUIRED_FIELDS if not _field_is_filled(document, field)]
    if missing:
        msg = (
            "Live mode is not authorized: AUTHORIZATION.md is missing required "
            f"field(s): {', '.join(missing)}."
        )
        raise NotAuthorizedError(msg)
