---
id: owasp-llm-top-10-2025
title: "OWASP Top 10 for LLM Applications 2025 (v2.0)"
publisher: "OWASP (GenAI Security Project)"
source_url: "https://genai.owasp.org/resource/owasp-top-10-for-llm-applications-2025/"
publisher_last_updated: "2024-11-18"
date_retrieved: "2026-09-07"
last_verified: "2026-09-07"
status: current
category: governance
applicability: high
vetted_by: ai-triage
tags: [agent-brain, governance, owasp, llm-security]
---

# OWASP Top 10 for LLM Applications 2025

Version 2.0, published 2024-11-18 by the OWASP GenAI Security Project. A
community-maintained ranking of the most critical security risks in
LLM-powered applications. **A newer "2026" edition resource already exists
on `genai.owasp.org`** — check `source_url` at next refresh and update this
note's `id`/title if it has since become the current edition.

## The ten risks (2025 / v2.0)

1. LLM01: Prompt Injection
2. LLM02: Sensitive Information Disclosure
3. LLM03: Supply Chain
4. LLM04: Data and Model Poisoning
5. LLM05: Improper Output Handling
6. LLM06: Excessive Agency
7. LLM07: System Prompt Leakage
8. LLM08: Vector and Embedding Weaknesses
9. LLM09: Misinformation
10. LLM10: Unbounded Consumption

## Why it matters here

`agent-brain-triage` doesn't currently call an LLM at all — triage is pure
rule-based scoring (`triage.py`). But the two risks most relevant to *how
this project is designed* are:

- **LLM02 (Sensitive Information Disclosure)** — the whole reason live mode
  is gated: government email content is exactly the kind of sensitive data
  this risk category is about, whether or not an LLM is in the loop yet.
- **LLM06 (Excessive Agency)** — the reason the Graph scope is `Mail.Read`
  only and the CLI never sends, deletes, or moves mail: an agent should
  have no more capability than its task strictly requires.

If categorization is ever upgraded from rule-based to LLM-assisted, revisit
this note before doing so — that change would newly implicate LLM01, LLM04,
and LLM09 in ways the current rule-based design doesn't.

## Obligations this project actually acts on

- No email body content is sent to any external LLM API — categorization
  in `triage.py` is local, rule-based, and inspectable (LLM02).
- Graph scope stays `Mail.Read`-only; no autonomous send/delete/move, ever,
  regardless of how "smart" triage becomes later (LLM06).
- If LLM-assisted triage is added later, require human review of any
  action taken on its output before it's treated as final (mitigates
  LLM09's misinformation risk from silently over-trusted output).

## Related

- [[gov-email-ai-considerations]]
- `../../src/agent_brain_triage/graph_client.py` (`GRAPH_SCOPES`)
