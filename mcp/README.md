# MCP Setup

This project was generated with MCP support from Code Factory.

## Included MCP servers

- Filesystem MCP
- GitHub MCP
- Playwright MCP
- OpenAI Docs MCP

Optional MCPs are documented in `mcp/servers/`.

## First test in VS Code

1. Open this project in VS Code.
2. Reload the window: `Ctrl+Shift+P → Developer: Reload Window`.
3. Open Copilot Chat in Agent Mode.
4. Ask: `List available MCP tools.`
5. Test: `Use MCP filesystem to read AGENTS.md and docs/project-package.md.`

## Path assumption

The default config assumes:

```txt
PRODTEMPLATE/
  CodeFactory-Memory/
  code-project-factory-v3-1-complete/
    projects/
      yourproject/
```

If your memory vault is elsewhere, update `.vscode/mcp.json`.
