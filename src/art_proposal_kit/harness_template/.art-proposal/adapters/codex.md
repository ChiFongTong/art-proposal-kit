# Adapter: Codex

This adapter explains how to use Art Proposal Kit v2 in Codex with the `art-proposal` CLI and root-level proposal files.

## Setup

1. Create or open the folder that represents one proposal workspace.
2. Run `art-proposal init --adapter codex`.
3. Put user materials, notes, call texts, or references in the workspace where Codex can read them.

## Suggested First Prompt

```text
Please use Art Proposal Kit. Read .art-proposal/constitution.md, .art-proposal/workflow.md, and .art-proposal/context-budget.md first. Then execute .art-proposal/commands/art.intake.md for this workspace root and create or update dossier.md and brief.md.
```

## Working Pattern

- Use `art-proposal check` to identify the next workflow command.
- Ask Codex to read the specific command file before each phase.
- Keep proposal outputs in the workspace root.
- Ask Codex to update `dossier.md` whenever new user information appears.
- Ask Codex to run `art.review` before drafting `proposal.md`.

## Guardrails

- Do not ask Codex to build an agent runtime, start a service, or call an LLM provider from the CLI.
- If Codex proposes unsupported theory, artists, or technology, require it to mark them as `candidate` or `ai_suggestion`.
- If a gate returns `block`, ask Codex to fix the blocked source document before continuing.
