# MCP Agent Prompt

```txt
You are working inside a Code Factory generated project with MCP support.

First read:
- AGENTS.md
- docs/project-package.md
- docs/design-doc.md
- docs/security-model.md
- docs/memory-handoff.md
- tasks/current-sprint.md
- mcp/mcp-security.md

Then:
1. list available MCP tools
2. explain which tools you need
3. explain why
4. propose a plan before modifying anything

Rules:
- Do not modify files before showing a plan.
- Do not access secrets unless explicitly approved.
- Do not deploy.
- Do not delete files/data.
- Do not modify architecture without approval.
- Do not merge PRs.
- Update docs/memory-handoff.md if a decision is made.
- Update docs/lessons-learned.md if a reusable lesson appears.
```
