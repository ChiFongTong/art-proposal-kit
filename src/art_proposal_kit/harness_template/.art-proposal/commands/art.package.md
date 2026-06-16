# Command: art.package

Use this command to create the final proposal package after review allows packaging.

## Required Reading

1. `.art-proposal/constitution.md`
2. `.art-proposal/workflow.md`
3. `.art-proposal/context-budget.md`
4. `.art-proposal/agents/proposal-editor.md`
5. `.art-proposal/templates/proposal.md`
6. `review.md`

## Mode

Grounded Mode.

## Steps

1. Confirm `review.md` allows packaging.
2. Use only approved content from dossier, art spec, research, technical plan, production plan, and submission brief.
3. Draft root-level `proposal.md` in the requested language and format.
4. Remove unresolved candidates, unsupported references, and out-of-scope technologies from the main proposal.
5. Add submission notes for word count, file format, attachments, and other call-specific requirements.

## Output

- `proposal.md`
- Optional short artist statement, technical summary, budget summary, or slide outline if required by the submission brief

## Stop Conditions

Do not package when `review.md` is missing, stale, or blocked.
