from __future__ import annotations

from copy import deepcopy

COMMANDS = [
    {
        "name": "art.init",
        "file": ".art-proposal/commands/art.init.md",
        "summary": "Initialize the current folder as a root-level proposal workspace.",
        "mode": "Setup",
        "outputs": [".art-proposal/", "dossier.md", "brief.md"],
        "next": "art.intake",
    },
    {
        "name": "art.check",
        "file": ".art-proposal/commands/art.check.md",
        "summary": "Check harness integrity and proposal workflow state.",
        "mode": "Setup",
        "outputs": ["workspace status", "next command"],
        "next": None,
    },
    {
        "name": "art.intake",
        "file": ".art-proposal/commands/art.intake.md",
        "summary": "Create the initial grounded dossier and creative brief.",
        "mode": "Exploratory then Grounded",
        "outputs": ["dossier.md", "brief.md"],
        "next": "art.clarify or art.spec",
    },
    {
        "name": "art.ingest",
        "file": ".art-proposal/commands/art.ingest.md",
        "summary": "Extract source-backed facts from user materials and call documents.",
        "mode": "Grounded",
        "outputs": ["updated dossier.md", "research.md", "submission-brief.md"],
        "next": "art.clarify or art.spec",
    },
    {
        "name": "art.clarify",
        "file": ".art-proposal/commands/art.clarify.md",
        "summary": "Reduce high-impact unknowns before spec, plan, review, or package.",
        "mode": "Grounded",
        "outputs": ["clarification questions", "updated dossier.md"],
        "next": "art.spec",
    },
    {
        "name": "art.spec",
        "file": ".art-proposal/commands/art.spec.md",
        "summary": "Create the artistic specification from confirmed dossier content.",
        "mode": "Grounded",
        "outputs": ["art-spec.md", "updated research.md"],
        "next": "art.plan",
    },
    {
        "name": "art.plan",
        "file": ".art-proposal/commands/art.plan.md",
        "summary": "Create technical and production plans within the capability envelope.",
        "mode": "Grounded",
        "outputs": ["technical-plan.md", "production-plan.md"],
        "next": "art.review",
    },
    {
        "name": "art.review",
        "file": ".art-proposal/commands/art.review.md",
        "summary": "Run the quality gates before packaging a formal proposal.",
        "mode": "Grounded",
        "outputs": ["review.md", "can_package decision"],
        "next": "art.package when review allows it",
    },
    {
        "name": "art.package",
        "file": ".art-proposal/commands/art.package.md",
        "summary": "Draft the final proposal package after review allows packaging.",
        "mode": "Grounded",
        "outputs": ["proposal.md"],
        "next": None,
    },
]


def command_registry() -> list[dict[str, object]]:
    return deepcopy(COMMANDS)
