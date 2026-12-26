# Codex Task Prompt

```txt
Use AGENTS.md as global instructions.

Read:
- docs/project-package.md
- docs/prd.md
- docs/design-doc.md
- docs/tech-stack.md
- docs/security-model.md
- docs/memory-handoff.md
- tasks/current-sprint.md

Act as the relevant agent from /agents for this task.

Implement task #1 only.

Constraints:
- Do not modify files outside scope.
- Do not change architecture without approval.
- Respect V1 Scope.
- Add or update tests.
- Preserve security requirements.
- Respect the design system for UI work.
- Update docs/lessons-learned.md if a reusable lesson appears.

Before coding:
- provide a short implementation plan.

After coding:
- summarize files changed
- list tests added
- list risks
- propose memory updates
```
