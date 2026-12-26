# MCP QA Prompt

```txt
Act as QA/Security Agent with MCP tools.

Read:
- AGENTS.md
- docs/project-package.md
- docs/qa-checklist.md
- docs/security-model.md
- mcp/mcp-security.md

Use Playwright MCP to test the local app at http://localhost:3000.

Tasks:
1. open the app
2. test the main user flow
3. test empty/error states where possible
4. take screenshots if useful
5. report UI slop or UX inconsistencies
6. update docs/qa-checklist.md with findings
7. suggest fixes but do not modify source code without approval
```
