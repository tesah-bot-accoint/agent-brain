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
`qa-engineer` (5), `l1-support-engineer` (5) — 21 task-agents, in both
`.claude/agents/<role>/` and `.github/agents/` (see folder-structure note
below for why the two aren't laid out the same way).

**Not yet built** — roadmap for the remaining ~26 roles once the pilot is
reviewed:

**Support team (13 total, 1 built)**: L1 Support Engineer ✅, L2 Support
Engineer, L3/Escalation Support Engineer, Incident Manager, SRE, Production
Support DBA, Security Incident Responder, Fraud Operations Analyst,
Compliance/Audit Support Specialist, Hotfix Release Coordinator, Support
Knowledge Base Specialist, Support Metrics Analyst, Support Team Lead.

**Enhancements team (18 total, 2 built)**: Product Owner, Scrum Master ✅,
Business Analyst, Solutions/Software Architect, Backend Engineer ✅,
Frontend Engineer, Platform/Infrastructure Engineer, QA/Test Engineer ✅,
DevOps Engineer, Feature DBA, Security Engineer (AppSec), Compliance
Analyst, UX/UI Designer, Release Manager, Technical Writer, Data/Reporting
Analyst, Tech Lead/Code Reviewer, Third-Party Integration Manager.

## Folder-structure difference between Claude and Copilot — a real platform limitation

Verified against current docs/issue trackers, not assumed:

- **Claude Code** (`.claude/agents/`) scans **recursively**, so real
  nested role subfolders work: `.claude/agents/scrum-master/sprint-planner.md`.
  Agent identity comes from the `name` frontmatter field, not the file
  path, so every task-agent's `name` is role-prefixed
  (`scrum-master-sprint-planner`) to stay unique across the whole tree.
- **GitHub Copilot** (`.github/agents/`) does **not** reliably discover
  agents in nested folders as of this writing (open microsoft/vscode and
  github/copilot-cli issues, March–April 2026) — agents must sit flat at
  the top level of `.github/agents/`. So the Copilot side uses flat files
  with the same role-prefixed names as filenames:
  `.github/agents/scrum-master-sprint-planner.agent.md`. Same content,
  different physical layout, purely to work around today's Copilot
  limitation — revisit flattening once Copilot ships recursive discovery.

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
