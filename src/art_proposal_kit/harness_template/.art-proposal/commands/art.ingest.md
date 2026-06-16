# Command: art.ingest

Use this command when the user provides documents, artwork notes, technical files, open calls, budgets, venue details, or prior proposals.

## Required Reading

1. `.art-proposal/constitution.md`
2. `.art-proposal/workflow.md`
3. `.art-proposal/context-budget.md`
4. `.art-proposal/agents/context-curator.md`
5. `.art-proposal/templates/dossier.md`
6. `.art-proposal/templates/submission-brief.md`
7. `.art-proposal/rubrics/grounding-gate.md`

## Mode

Grounded Mode.

## Steps

1. Identify each source and its type.
2. Extract only information relevant to the current proposal.
3. Add source-backed claims to `dossier.md`.
4. If the source is a theory text, artwork reference, artist reference, or technical reference, update `research.md`.
5. If the source is a call, grant, residency, exhibition brief, or assignment, update `submission-brief.md`.
6. Mark each extracted item as `confirmed`, `candidate`, `inferred`, `unknown`, or `rejected`.
7. Run a light Grounding Gate check for source quality.

## Output

- Updated `dossier.md`
- Updated `research.md` when applicable
- Updated `submission-brief.md` when applicable
- List of material that is not yet usable in the proposal

## Stop Conditions

Do not summarize documents into formal proposal language until the dossier state is updated.
