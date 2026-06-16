# Rubric: Grounding Gate

## Purpose

Check whether artistic, theoretical, technical, and contextual claims have acceptable sources and states.

## Required Reading

- `.art-proposal/constitution.md`

## Required Inputs

- `dossier.md`
- `brief.md`
- `art-spec.md`
- `research.md` if present
- User-provided sources

## Pass

- Core artistic direction is confirmed by user input or dossier state.
- Core theory and references have clear sources.
- Candidate and inferred content is labeled and not written as fact.
- Rejected content does not appear in the main direction.

## Revise

- Some claims need better source labels.
- Candidate references are useful but need user confirmation.
- Minor wording makes uncertain content sound too certain.

## Block

- Main proposal depends on unsourced theory, artist references, or technical claims.
- AI suggestions are written as user commitments.
- Rejected content reappears as a main direction.

## Output Format

```yaml
gate: grounding_gate
status: pass | revise | block
issues:
required_actions:
can_proceed:
```
