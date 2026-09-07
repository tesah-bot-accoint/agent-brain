---
type: mcp-server
tags: [agent-brain, mcp, github]
---

# GitHub

Used to host and version this project. Relevant limitation discovered while
building this project: an MCP GitHub integration authenticated as a GitHub
App installation is typically scoped to specific repositories the app was
installed on, and an installation token generally **cannot create new
repositories** (that requires a user OAuth token with broader `repo`
scope). Repository creation for a new project like this one is therefore a
step a human does directly on GitHub, after which the same integration can
be granted access to the newly created repo for cloning, pushing, and PRs.

## Related

- [[overview]]
