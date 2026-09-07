---
id: cisa-secure-by-design
title: "Secure by Design"
publisher: "CISA (with FBI, NSA, and international partners)"
source_url: "https://www.cisa.gov/securebydesign"
publisher_last_updated: "ongoing (joint guidance updated periodically)"
date_retrieved: "2026-09-07"
last_verified: "2026-09-07"
status: current
category: governance
applicability: medium
vetted_by: ai-triage
tags: [agent-brain, governance, cisa, secure-by-design]
---

# CISA Secure by Design

A set of principles, published jointly by CISA, FBI, NSA, and international
partner agencies, for technology providers to build product safety into
their processes rather than bolting security on afterward. Aimed
principally at commercial software manufacturers, but the underlying
principles generalize cleanly to an internal tool built for a government
agency.

## Three core principles

1. **Take Ownership of Customer Security Outcomes** — security is the
   producer's responsibility, not something pushed onto the end user via
   optional configuration.
2. **Embrace Radical Transparency and Accountability** — be open about
   design decisions and known risks rather than obscuring them.
3. **Lead From the Top** — security decisions need real organizational
   accountability, not just an engineering-level checkbox.

## Why it matters here

`applicability: medium` rather than `high` — this project is an internal
tool, not a shipped commercial product, so not every recommendation (e.g.
no-extra-charge MFA) translates directly. What does translate is the
"secure by default, not by configuration" posture.

## Obligations this project actually acts on

- **Secure by default**: `--dry-run` is the default CLI mode; `--live`
  requires deliberate opt-in via two separate signals
  (`AUTHORIZATION.md` + `AGENCY_AUTHORIZED=true`), not a single flag a user
  could set by accident.
- **Radical transparency**: this vault, including this note, is meant to be
  read by whoever is deciding whether to authorize live mode — the design
  isn't hidden in code comments only.
- **Accountability at the top**: `AUTHORIZATION.md` requires a named
  `Approver name`, not an anonymous or implied approval.

## Related

- [[../03-Hooks/overview]]
- `../../AUTHORIZATION.md` (repo root)
