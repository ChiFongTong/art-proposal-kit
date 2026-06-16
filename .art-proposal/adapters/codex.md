# Adapter: Codex

This adapter explains how to use Art Proposal Kit v1 in Codex without any CLI or runtime.

## Setup

1. Copy `.art-proposal/` into the target art project.
2. Create `proposals/001-project-name/`.
3. Put user materials, notes, call texts, or references in the project where Codex can read them.

## Suggested First Prompt

```text
Please use Art Proposal Kit. Read .art-proposal/constitution.md and .art-proposal/workflow.md first, then execute .art-proposal/commands/art.intake.md for proposals/001-project-name/.
```

## Working Pattern

- Ask Codex to read the specific command file before each phase.
- Keep proposal outputs inside `proposals/001-project-name/`.
- Ask Codex to update `dossier.md` whenever new user information appears.
- Ask Codex to run `art.review` before drafting `proposal.md`.

## Guardrails

- Do not ask Codex to create a CLI, install packages, or start a service.
- If Codex proposes unsupported theory, artists, or technology, require it to mark them as `candidate` or `ai_suggestion`.
- If a gate returns `block`, ask Codex to fix the blocked source document before continuing.

