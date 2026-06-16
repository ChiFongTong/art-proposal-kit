# Rubric: Proposal Gate

## Purpose

Check whether the proposal materials are coherent, credible, and ready to package.

## Required Reading

- `.art-proposal/constitution.md`

## Required Inputs

- `brief.md`
- `art-spec.md`
- `research.md`
- `technical-plan.md`
- `production-plan.md`
- Draft `proposal.md` if already created

## Pass

- Artistic proposition is clear.
- Audience experience, research context, technical plan, and production plan support each other.
- The main plan is specific enough to review.
- Uncertainty is marked honestly.

## Revise

- Text needs clearer structure or stronger connection between art and technology.
- Some sections are repetitive, vague, or overclaimed.
- Production and technical details need consolidation.

## Block

- Proposal contradicts dossier or review decisions.
- Proposal is mostly generic language without a concrete work.
- Core proposal relies on unresolved unknowns.
- Technical feasibility and artistic intent are disconnected.

## Output Format

```yaml
gate: proposal_gate
status: pass | revise | block
issues:
required_actions:
can_proceed:
```
