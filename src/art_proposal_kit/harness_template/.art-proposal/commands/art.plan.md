# Command: art.plan

Use this command to produce technical and production plans that fit the Art Spec and Capability Envelope.

## Required Reading

1. `.art-proposal/constitution.md`
2. `.art-proposal/workflow.md`
3. `.art-proposal/context-budget.md`
4. `.art-proposal/agents/technical-producer.md`
5. `.art-proposal/templates/dossier.md`
6. `.art-proposal/templates/art-spec.md`
7. `.art-proposal/templates/technical-plan.md`
8. `.art-proposal/templates/production-plan.md`
9. `.art-proposal/rubrics/capability-gate.md`

## Mode

Grounded Mode.

## Steps

1. Translate Art Spec into an interaction flow, system architecture, hardware list, software list, and data flow.
2. Map every technical requirement to the Capability Envelope.
3. Mark high-risk or uncertain items and define a downgrade plan.
4. Build a production plan covering milestones, budget categories, team roles, venue needs, testing, installation, and maintenance.
5. Run Capability Gate and revise until no core plan item is outside scope.

## Output

- `technical-plan.md`
- `production-plan.md`
- Capability risks and required revisions

## Stop Conditions

Do not propose a core technical mechanism that lacks confirmed capability, confirmed support, or a downgrade plan.
