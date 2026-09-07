"""Microsoft Graph authentication via MSAL device-code flow.

No client secret is embedded or required for the device-code flow (it's
designed for public/native clients). App-registration details come from
environment variables — see `.env.example`. This module is only imported
when `--live` mode is actually invoked; `--dry-run` never touches it.
"""

from __future__ import annotations

import os

from .graph_client import GRAPH_SCOPES


class MissingConfigurationError(Exception):
    """Raised when required app-registration environment variables are unset."""


def get_access_token() -> str:
    """Acquire a Graph access token via MSAL device-code flow.

    Reads `MS_CLIENT_ID` and `MS_TENANT_ID` from the environment. Caches
    nothing to disk; each run re-authenticates interactively.

    Returns:
        A bearer access token scoped to `Mail.Read`.

    Raises:
        MissingConfigurationError: If `MS_CLIENT_ID` or `MS_TENANT_ID` is unset.
        RuntimeError: If MSAL fails to acquire a token.
    """
    client_id = os.environ.get("MS_CLIENT_ID")
    tenant_id = os.environ.get("MS_TENANT_ID")
    if not client_id or not tenant_id:
        msg = (
            "MS_CLIENT_ID and MS_TENANT_ID must be set (see .env.example). "
            "These come from your agency's app registration, not this project."
        )
        raise MissingConfigurationError(msg)

    import msal

    app = msal.PublicClientApplication(
        client_id=client_id,
        authority=f"https://login.microsoftonline.com/{tenant_id}",
    )
    flow = app.initiate_device_flow(scopes=GRAPH_SCOPES)
    if "user_code" not in flow:
        msg = f"Failed to start device-code flow: {flow.get('error_description', flow)}"
        raise RuntimeError(msg)

    print(flow["message"])
    result = app.acquire_token_by_device_flow(flow)

    if "access_token" not in result:
        msg = f"Failed to acquire token: {result.get('error_description', result)}"
        raise RuntimeError(msg)
    return result["access_token"]
