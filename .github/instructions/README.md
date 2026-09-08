# Path-scoped instructions

Empty — planning placeholder.

GitHub Copilot supports path-scoped custom instructions: one file per
concern, each with an `applyTo` glob in its frontmatter deciding which
files trigger it, e.g.:

```
.github/instructions/
  tests.instructions.md      # applyTo: "tests/**"
  triage-core.instructions.md # applyTo: "src/agent_brain_triage/{triage,todo}.py"
```

This complements (doesn't replace) `.github/copilot-instructions.md`,
which applies repo-wide. Candidate first file for this project: an
`applyTo: "src/agent_brain_triage/{auth,graph_client,authorization}.py"`
instructions file restating this repo's one hard rule — `Mail.Read`-only
scope, the authorization gate can't be weakened — right where Copilot is
actually editing that code, not just in the repo-wide instructions.

Not built yet.
