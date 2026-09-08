---
type: project
tags: [agent-brain, role-agents, payment-app-template]
---

# Role-Agent Library

A role-based agent template for an enterprise payment application's
**Support team** and **Enhancements team** — not something that operates on
`agent-brain` itself. `agent-brain` has no payment-processing code; this
library is stored here because `agent-brain` is the reference home for
agent-design patterns (see [[../../05-Agents/overview]]), and is meant to
be copied into an actual payment-app repo's `.claude/agents/` and
`.github/agents/`.

Each **role** (e.g. Scrum Master) is a folder of narrow **task-agents**
(e.g. sprint-planner, standup-digest-writer) that collectively cover that
role's job — one agent per discrete task, not one agent per role. This
mirrors [[../../01-Architecture/overview]]'s point about scoped tool
access: a task-agent given only what its one task needs is a safety
property, not just organization.

## Status: pilot (4 of 31 roles built)

**Built**: `scrum-master` (6 tasks), `backend-engineer` (5),
`qa-engineer` (5), `l1-support-engineer` (5) — 21 task-agents, identically
structured in both `.claude/agents/<role>/` and `.github/agents/<role>/`
(see folder-structure note below for a Copilot-specific caveat on that).

**Not yet built** — roadmap for the remaining 27 roles once the pilot is
reviewed:

**Support team (13 total, 1 built)**: L1 Support Engineer ✅, L2 Support
Engineer, L3/Escalation Support Engineer, Incident Manager, SRE, Production
Support DBA, Security Incident Responder, Fraud Operations Analyst,
Compliance/Audit Support Specialist, Hotfix Release Coordinator, Support
Knowledge Base Specialist, Support Metrics Analyst, Support Team Lead.

**Enhancements team (18 total, 3 built)**: Product Owner, Scrum Master ✅,
Business Analyst, Solutions/Software Architect, Backend Engineer ✅,
Frontend Engineer, Platform/Infrastructure Engineer, QA/Test Engineer ✅,
DevOps Engineer, Feature DBA, Security Engineer (AppSec), Compliance
Analyst, UX/UI Designer, Release Manager, Technical Writer, Data/Reporting
Analyst, Tech Lead/Code Reviewer, Third-Party Integration Manager.

## Both trees use real nested role folders — with one known caveat for Copilot

`.claude/agents/<role>/<task>.md` and `.github/agents/<role>/<task>.agent.md`
are now structurally identical (same role folders, same task filenames,
just a different extension and a `name` field carrying the role prefix
instead of the filename). Kept this way deliberately for human/organizational
consistency, even though the two platforms don't currently support it
equally:

- **Claude Code** scans `.claude/agents/` **recursively** — nested role
  subfolders are the documented, fully-supported way to organize agents.
  Identity comes from the `name` frontmatter field, not the file path, so
  every task-agent's `name` is role-prefixed (`scrum-master-sprint-planner`)
  to stay unique across the whole tree regardless of folder layout.
- **GitHub Copilot** does **not** yet reliably discover agents nested under
  `.github/agents/**/*.agent.md` — open microsoft/vscode and
  github/copilot-cli issues (still unresolved as of April 2026) confirm
  this, and GitHub's own community discussion calls the available
  workarounds (symlinks, `applyTo`-scoped instructions, a parent file
  pointing at children) "brittle and inconsistent." **So today, Copilot
  may not auto-discover these role-folder agents** — the folders exist for
  organizational consistency with Claude Code and to be ready once Copilot
  ships recursive discovery (tracked in the issues above), not as a
  guarantee they work in Copilot right now. If live Copilot discovery is
  needed immediately, the fallback is flattening `.github/agents/` back to
  role-prefixed filenames at the top level — structurally straightforward
  to redo if that turns out to matter more than the folder consistency.

## Design decisions carried from the pilot

- No fixed `task_type` taxonomy (tool/documentation/research/etc.) on each
  task-agent — freeform per role, same frontmatter shape as the original 8
  generic agents (`name`, `description`, `tools`).
- No documented external-system integration notes yet (e.g. "connects to
  Jira") — a deliberately deferred later step.
- Role-specific task-agents never duplicate the 8 generic, cross-role
  agents already at the top level of `.claude/agents/`/`.github/agents/`
  (`code-reviewer`, `test-writer`, `debugger`, `refactorer`,
  `documentation-writer`, `release-manager`, `security-reviewer`,
  `dependency-updater`) — e.g. `backend-engineer/` has no code-review task
  of its own; it reuses the shared `code-reviewer`.
- Payment-domain discipline threaded through every relevant task-agent:
  never real cardholder data (`qa-engineer-test-data-generator` uses only
  well-known test PANs), never log sensitive authentication data, flag
  (don't quietly resolve) anything that looks like fraud or touches
  compliance-sensitive data.

## Related

- [[../../05-Agents/overview]]
- [[../../01-Architecture/overview]]
- [[../../06-Governance/gov-email-ai-considerations]] — same "flag rather
  than silently resolve sensitive decisions" discipline, different domain
