# MCP Security Rules

## Golden Rule

MCP tools extend agent capabilities. Treat MCP access like permissions.

## General Rules

- Use least privilege.
- Do not expose secrets unless explicitly approved.
- Do not expose production credentials.
- Do not allow agents to deploy without human approval.
- Do not allow agents to delete data without human approval.
- Do not connect payment/database/deployment MCPs unless the project requires them.
- Log important actions in `docs/memory-handoff.md`.
- Add reusable learnings to `docs/lessons-learned.md`.

## Human Approval Required Before

- GitHub PR merge
- production deployment
- database migration
- Stripe changes
- auth changes
- secret changes
- deleting files/data
- modifying MCP permissions
