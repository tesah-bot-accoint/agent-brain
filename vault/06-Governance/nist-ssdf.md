---
id: nist-ssdf-sp-800-218
title: "Secure Software Development Framework (SSDF) — NIST SP 800-218"
publisher: NIST
source_url: "https://csrc.nist.gov/projects/ssdf"
publisher_last_updated: "2022 (v1.1)"
date_retrieved: "2026-09-07"
last_verified: "2026-09-07"
status: current
category: governance
applicability: high
vetted_by: ai-triage
tags: [agent-brain, governance, nist, secure-development]
---

# NIST Secure Software Development Framework (SSDF, SP 800-218)

A set of high-level, outcome-based secure-development practices meant to be
integrated into whatever SDLC an organization already uses. Version 1.1 is
the current published version; **NIST opened SP 800-218r1 (v1.2) for public
comment in December 2025** per Executive Order 14306 — check `source_url`
at next refresh to see whether r1 has since finalized and superseded v1.1.

## Structure

19 practices / 42 tasks across four practice groups:

- **PO — Prepare the Organization**: policies, roles, toolchains.
- **PS — Protect the Software**: protect all forms of code (including
  credentials and secrets) from unauthorized access and tampering.
- **PW — Produce Well-Secured Software**: secure coding, code review,
  static/dynamic analysis, testing.
- **RV — Respond to Vulnerabilities**: identify, triage, and remediate
  vulnerabilities in released software and its dependencies.

## Why it matters here

`agent-brain-triage` is itself software being built for a government
agency — SSDF is about how *this codebase* should be developed and
maintained, distinct from NIST AI RMF's focus on the deployed system's
risk to its users.

## Obligations this project actually acts on

- **PS**: no client secret is embedded anywhere (the MSAL device-code flow
  in `auth.py` needs none); `.env` holding real config is git-ignored.
- **PW**: security-relevant changes (anything touching `auth.py`,
  `graph_client.py`, or `authorization.py`) get reviewed before merge, and
  the test suite (`tests/`) covers the authorization-refusal path
  explicitly, not just the happy path.
- **RV**: dependencies (`msal`, `httpx`) are pinned with minimum versions
  in `pyproject.toml` and should be checked for known vulnerabilities
  before each release, not just at initial setup.
- **PO**: this note itself — documenting which practices are actually
  followed — is meant to go into the packet supporting the
  `AUTHORIZATION.md` request, not just live in this vault unread.

## Related

- [[../03-Hooks/overview]]
- [[gov-email-ai-considerations]]
