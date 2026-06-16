# Command: art.check

Use this command to inspect whether the current folder is a complete Art Proposal Kit workspace and identify the next workflow command.

## Required Reading

1. `.art-proposal/constitution.md`
2. `.art-proposal/workflow.md`
3. `.art-proposal/context-budget.md`

## Mode

Setup Mode.

## CLI Entry

```text
art-proposal check [--json]
```

## Checks

1. Verify `.art-proposal/` exists and contains required harness files.
2. Verify root-level starter files `dossier.md` and `brief.md` exist.
3. Detect which downstream proposal files are missing.
4. Detect whether `review.md` is older than proposal source files.
5. Detect whether `proposal.md` is older than reviewed source files.
6. Suggest the next command without evaluating artistic quality.

## Output

- Human-readable workspace status by default.
- Machine-readable JSON when `--json` is used.
- A suggested next command such as `art.intake`, `art.spec`, `art.plan`, `art.review`, or `art.package`.

## Stop Conditions

Do not treat `art.check` as a replacement for `art.review`. Structural completeness does not mean the proposal is grounded, feasible, or ready to submit.
