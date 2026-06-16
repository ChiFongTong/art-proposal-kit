# Art Proposal Kit Command Index

This index maps stable `art.*` command names to their instruction files. Commands are instruction documents for AI agents and users; the CLI only initializes, checks, and lists them.

| Command | File | Purpose | Main Outputs |
| --- | --- | --- | --- |
| `art.init` | `.art-proposal/commands/art.init.md` | Initialize the current folder as a root-level proposal workspace. | `.art-proposal/`, `dossier.md`, `brief.md` |
| `art.check` | `.art-proposal/commands/art.check.md` | Check workspace structure and suggest the next command. | status, next command |
| `art.intake` | `.art-proposal/commands/art.intake.md` | Capture the first grounded proposal context. | `dossier.md`, `brief.md` |
| `art.ingest` | `.art-proposal/commands/art.ingest.md` | Ingest user materials, source documents, calls, and references. | updated `dossier.md`, `research.md`, `submission-brief.md` |
| `art.clarify` | `.art-proposal/commands/art.clarify.md` | Resolve high-impact unknowns before later stages. | questions, updated `dossier.md` |
| `art.spec` | `.art-proposal/commands/art.spec.md` | Produce the artistic specification. | `art-spec.md`, research needs |
| `art.plan` | `.art-proposal/commands/art.plan.md` | Produce technical and production plans. | `technical-plan.md`, `production-plan.md` |
| `art.review` | `.art-proposal/commands/art.review.md` | Run quality gates before formal packaging. | `review.md`, `can_package` decision |
| `art.package` | `.art-proposal/commands/art.package.md` | Draft the formal proposal after review allows it. | `proposal.md` |

## CLI Helpers

```text
art-proposal init
art-proposal check
art-proposal commands
```
