# Rubric: Capability Gate

## Purpose

Check whether the technical and production plan fits the Capability Envelope.

## Required Reading

- `.art-proposal/constitution.md`

## Required Inputs

- `dossier.md`
- `art-spec.md`
- `technical-plan.md`
- `production-plan.md`
- `submission-brief.md` if present

## Pass

- Core technical system can be made by the user, collaborators, or confirmed external support.
- High-risk components have downgrade plans.
- Budget, schedule, venue, equipment, and maintenance constraints are addressed.
- Out-of-scope items are not part of the main plan.

## Revise

- Some risks or fallback plans need clearer wording.
- Budget, schedule, or maintenance details are incomplete but not central blockers.
- A candidate technology can remain if clearly marked as research or optional.

## Block

- Main proposal relies on unavailable skills, equipment, budget, venue, or collaborators.
- High-risk technology has no fallback.
- Production plan contradicts confirmed constraints.
- Safety, privacy, or audience risk is ignored.

## Output Format

```yaml
gate: capability_gate
status: pass | revise | block
issues:
required_actions:
can_proceed:
```
