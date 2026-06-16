# Rubric: Submission Gate

## Purpose

Check whether the proposal fits the actual call, grant, residency, exhibition, or assignment requirements.

## Required Reading

- `.art-proposal/constitution.md`

## Required Inputs

- `submission-brief.md`
- `proposal.md` if present
- `production-plan.md`
- Required attachments or summaries if present

## Pass

- Eligibility, deadline, language, format, word count, budget rules, and attachments are addressed.
- Proposal content responds to stated review criteria.
- Required technical, budget, timeline, portfolio, or media materials are listed.

## Revise

- Some format details or attachments need confirmation.
- Proposal could better align with review criteria.
- Budget or timeline needs formatting changes for the call.

## Block

- Eligibility is unknown or likely not met.
- Deadline, required format, or required attachment is missing.
- Proposal asks for support that the call explicitly does not provide.
- Submission brief is missing for a call-specific package.

## Output Format

```yaml
gate: submission_gate
status: pass | revise | block
issues:
required_actions:
can_proceed:
```
