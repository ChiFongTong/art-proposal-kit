# Command: art.init

Use this command when the current folder should become a single root-level proposal workspace.

## Required Reading

1. `.art-proposal/constitution.md`
2. `.art-proposal/workflow.md`
3. `.art-proposal/context-budget.md`
4. `.art-proposal/templates/dossier.md`
5. `.art-proposal/templates/brief.md`

## Mode

Setup Mode.

## CLI Entry

```text
art-proposal init [--adapter codex|claude-code] [--force]
```

## Steps

1. Treat the current folder as the proposal workspace.
2. Install `.art-proposal/` into the current folder.
3. Create `dossier.md` from `.art-proposal/templates/dossier.md` if missing.
4. Create `brief.md` from `.art-proposal/templates/brief.md` if missing.
5. Do not create `proposal/`, `proposals/`, or numbered proposal folders.
6. Print the next prompt for the selected adapter.

## Output

- `.art-proposal/`
- `dossier.md`
- `brief.md`
- Next prompt for `art.intake`

## Stop Conditions

Do not overwrite existing root proposal files. `--force` may reinstall `.art-proposal/`, but it must not overwrite `dossier.md`, `brief.md`, or any other proposal output.
