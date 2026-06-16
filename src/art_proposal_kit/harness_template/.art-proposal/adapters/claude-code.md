# Adapter: Claude Code

This adapter explains how to use Art Proposal Kit v2 in Claude Code with the `art-proposal` CLI and root-level proposal files.

## Setup

1. Create or open the folder that represents one proposal workspace.
2. Run `art-proposal init --adapter claude-code`.
3. Add available notes, open calls, image descriptions, budgets, or technical documents to the workspace.

## Suggested First Prompt

```text
Use the local Art Proposal Kit. First read .art-proposal/constitution.md, .art-proposal/workflow.md, and .art-proposal/context-budget.md. Then follow .art-proposal/commands/art.intake.md for this workspace root and create or update dossier.md and brief.md.
```

## Working Pattern

- Treat each `.art-proposal/commands/*.md` file as an executable instruction document.
- Keep `dossier.md` as the source of truth for confirmed, candidate, inferred, unknown, and rejected information.
- Ask Claude Code to cite which source document supports each important proposal claim.
- Require `art.review` before final packaging.

## Guardrails

- Do not assume a package manager beyond the installed `art-proposal` CLI.
- Keep formal proposal text in Grounded Mode.
- Keep exploratory suggestions outside the main proposal until the user confirms them.
- If `art-proposal check` reports stale review or proposal files, return to the suggested command before packaging.
