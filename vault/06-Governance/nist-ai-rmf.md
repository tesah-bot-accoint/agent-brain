---
id: nist-ai-rmf-100-1
title: "Artificial Intelligence Risk Management Framework (AI RMF 1.0)"
publisher: NIST
source_url: "https://nvlpubs.nist.gov/nistpubs/ai/nist.ai.100-1.pdf"
publisher_last_updated: "2023-01-26"
date_retrieved: "2026-09-07"
last_verified: "2026-09-07"
status: current
category: governance
applicability: high
vetted_by: ai-triage
tags: [agent-brain, governance, nist]
---

# NIST AI Risk Management Framework (AI RMF 1.0)

Published by NIST as NIST.AI.100-1 on January 26, 2023. A voluntary,
sector-agnostic framework for organizations designing, developing,
deploying, or using AI systems to manage AI risk and promote trustworthy,
responsible AI. NIST describes it as a living document with a formal review
expected no later than 2028, and it is currently being revised as part of
the White House AI Action Plan — check `source_url` at next refresh for a
newer revision.

## Structure

Four core functions, meant to be applied continuously rather than once:

- **Govern** — cultivate a risk-management culture; assign clear
  accountability.
- **Map** — establish context; identify risks specific to the system and
  use case.
- **Measure** — analyze, assess, and track identified risks.
- **Manage** — allocate resources to treat mapped and measured risks;
  respond, recover, communicate.

Trustworthiness characteristics the framework asks systems to be assessed
against: valid & reliable, safe, secure & resilient, accountable &
transparent, explainable & interpretable, privacy-enhanced, and fair with
harmful bias managed.

## Why it matters here

`agent-brain-triage` is exactly the kind of system this framework targets:
an AI-adjacent automation reading government email. It gives the vocabulary
and structure for the risk conversation that has to happen before
`AUTHORIZATION.md` is signed — not a substitute for that sign-off.

## Obligations this project actually acts on

- Before requesting authorization, write up a short risk **Map** for the
  "AI agent reads a government mailbox" use case (who's affected, what data
  is touched, what could go wrong).
- **Govern**: name a specific accountable approver — this is literally the
  `Approver name` field in `AUTHORIZATION.md`, not a generic sign-off.
- **Measure**: define concrete, checkable trustworthiness criteria for this
  project (e.g. `Mail.Read`-only scope, zero autonomous send/delete, every
  generated to-do item links back to its source message for verification).
- **Manage**: treat authorization as needing periodic review, not a
  one-time approval — see the note in `AUTHORIZATION.md` about re-checking
  the gate rather than assuming a past sign-off still applies indefinitely.

## Related

- [[../01-Architecture/overview]]
- [[gov-email-ai-considerations]]
