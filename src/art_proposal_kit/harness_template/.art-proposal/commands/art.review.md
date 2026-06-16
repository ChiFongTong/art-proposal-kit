# Command: art.review

Use this command before packaging a formal proposal.

## Required Reading

1. `.art-proposal/constitution.md`
2. `.art-proposal/workflow.md`
3. `.art-proposal/context-budget.md`
4. `.art-proposal/agents/gate-reviewer.md`
5. `.art-proposal/templates/review.md`
6. `.art-proposal/rubrics/grounding-gate.md`
7. `.art-proposal/rubrics/capability-gate.md`
8. `.art-proposal/rubrics/proposal-gate.md`
9. `.art-proposal/rubrics/submission-gate.md`

## Mode

Grounded Mode.

## Steps

1. Review `dossier.md`, `submission-brief.md`, `art-spec.md`, `research.md`, `technical-plan.md`, and `production-plan.md` if present.
2. Run Grounding Gate.
3. Run Capability Gate.
4. Run Proposal Gate.
5. Run Submission Gate if submission requirements are known.
6. Write `review.md` with `pass`, `revise`, or `block` for each gate.

## Output

- `review.md`
- Required actions
- Clear `can_package` decision

## Stop Conditions

If any gate is `block`, do not run `art.package`.
