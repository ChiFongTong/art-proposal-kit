# Adapter: Claude Code

This adapter explains how to use Art Proposal Kit v1 in Claude Code without any CLI or runtime.

## Setup

1. Copy `.art-proposal/` into the target art project.
2. Create `proposals/001-project-name/`.
3. Add available notes, open calls, images descriptions, budgets, or technical documents to the project.

## Suggested First Prompt

```text
Use the local Art Proposal Kit. First read .art-proposal/constitution.md and .art-proposal/workflow.md. Then follow .art-proposal/commands/art.intake.md and create the initial files under proposals/001-project-name/.
```

## Working Pattern

- Treat each `.art-proposal/commands/*.md` file as an executable instruction document.
- Keep `dossier.md` as the source of truth for confirmed, candidate, inferred, unknown, and rejected information.
- Ask Claude Code to cite which source document supports each important proposal claim.
- Require `art.review` before final packaging.

## Guardrails

- Do not use slash commands unless the user creates them manually.
- Do not assume a package manager, build step, or external service.
- Keep formal proposal text in Grounded Mode.
- Keep exploratory suggestions outside the main proposal until the user confirms them.

