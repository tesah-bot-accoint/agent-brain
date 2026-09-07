---
type: governance-synthesis
tags: [agent-brain, governance, government, legal-caveat]
vetted_by: ai-triage
last_verified: "2026-09-07"
---

# AI agents + government email — what to check before authorizing

This note is a synthesis, not a vetted external source like the other notes
in this folder — it exists to flag the categories of obligation an approver
should independently verify before filling in `AUTHORIZATION.md`, drawing
on [[nist-ai-rmf]], [[nist-ssdf]], [[owasp-llm-top-10]], and
[[cisa-secure-by-design]].

> **This is AI-assisted source-quality triage, not legal review.** Nothing
> in this vault is a compliance certification, a legal opinion, or an
> attestation that this project conforms to any framework named here. An
> actual approver with the authority to sign `AUTHORIZATION.md` needs to
> independently confirm the items below against their agency's own policy
> — this note is a starting checklist, not a substitute for that review.

## Categories worth checking with your agency before authorizing

- **Federal records management** — government email is frequently a
  federal record subject to retention rules (e.g. under the Federal
  Records Act). Confirm that generating a derived to-do note from message
  content doesn't itself create a new record-management obligation, and
  that the tool doesn't alter, move, or delete anything that would affect
  retention.
- **PII / CUI handling** — confirm whether any mail in scope could contain
  Controlled Unclassified Information or other regulated personal data,
  and whether local, agency-boundary-contained processing (this project's
  design — see [[owasp-llm-top-10]]) is sufficient for that classification.
- **Rules of Behavior / acceptable use** — most agencies have a signed
  Rules of Behavior document governing what a user may connect to their
  official account; confirm this project's use is within that scope or
  gets an explicit exception.
- **Authorization boundary / ATO** — if this tool is used beyond a single
  individual's personal workflow, confirm whether it needs to be added to
  an existing Authorization to Operate boundary or requires its own.

## What this project deliberately does NOT claim

To keep scope honest and avoid implying compliance that hasn't been
verified, the following are explicitly **out of scope** for this project
and not represented anywhere as "handled":

- **SOC 2** — an audit standard for service organizations; not applicable,
  since no service is being operated for external customers here.
- **FedRAMP** — a cloud-service authorization program; not applicable
  unless this tool is later deployed as a hosted cloud service rather than
  run locally/on a schedule.
- **EO 14028 / agency-wide FISMA program obligations** — these are
  agency-level obligations, not something a single internal tool satisfies
  on its own; the agency's existing FISMA program governs this, this
  project doesn't replace it.
- **Export control / EAR** — no controlled cryptography or technology is
  involved; standard TLS via `httpx`/MSAL only.
- **HIPAA / GDPR** — no health data is processed; GDPR would only become
  relevant if EU personal data were in scope, which isn't assumed here.

## Related

- [[nist-ai-rmf]]
- [[nist-ssdf]]
- [[owasp-llm-top-10]]
- [[cisa-secure-by-design]]
- `../../AUTHORIZATION.md` (repo root)
