from pathlib import Path
required = [
    ".vscode/mcp.json",
    "mcp/README.md",
    "mcp/mcp-security.md",
    "prompts/mcp-agent-prompt.md",
    "prompts/mcp-qa-prompt.md",
]
def main():
    root = Path.cwd()
    print(f"Checking MCP setup in: {root}")
    ok = True
    for rel in required:
        path = root / rel
        if path.exists(): print(f"[OK] {rel}")
        else:
            print(f"[MISSING] {rel}"); ok = False
    print("\nMCP setup files are present." if ok else "\nSome MCP setup files are missing.")
if __name__ == "__main__": main()
