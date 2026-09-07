# Live-mode authorization

This file is the gate that `agent-brain-triage run --live` checks before it
will connect to a real mailbox (see `src/agent_brain_triage/authorization.py`).
**Every field below must be filled in by a human with the authority to
approve this**, and `AGENCY_AUTHORIZED=true` must also be set in the
environment. Neither alone is sufficient — both are required.

Until this is filled in, `--live` will refuse to run. `--dry-run` (the
default) works today, against synthetic data, with none of this filled in.

## Required fields

Agency name: _(unfilled)_

Approver name: _(unfilled)_

Approval date: _(unfilled)_

Scope approved: _(unfilled — expected: read-only inbox triage; no send,
delete, move, or write access)_

Data handling boundary confirmation: _(unfilled — expected: confirmation
that no email content is sent to any LLM/service outside the agency's
approved data boundary; see `vault/06-Governance/` for the compliance
considerations this should be checked against)_

## Notes

- The code never requests write scopes (`Mail.Read` only — see
  `graph_client.GRAPH_SCOPES`); this file governs whether it may run at
  all against a real mailbox, not what it's technically capable of asking for.
- Re-filling this file does not retroactively authorize any run that already
  happened — treat each `--live` invocation as needing this gate to be
  satisfied at run time, which it is (checked fresh on every invocation).
