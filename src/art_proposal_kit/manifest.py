from __future__ import annotations

from dataclasses import dataclass

KIT_VERSION = "0.0.1"
LAYOUT_VERSION = 2
WORKSPACE_MODEL = "root_proposal"

ADAPTERS = {"codex", "claude-code"}

REQUIRED_HARNESS_FILES = [
    "kit.json",
    "constitution.md",
    "workflow.md",
    "context-budget.md",
    "commands/index.md",
    "commands/art.init.md",
    "commands/art.check.md",
    "commands/art.intake.md",
    "commands/art.ingest.md",
    "commands/art.clarify.md",
    "commands/art.spec.md",
    "commands/art.plan.md",
    "commands/art.review.md",
    "commands/art.package.md",
    "templates/dossier.md",
    "templates/brief.md",
    "templates/art-spec.md",
    "templates/research.md",
    "templates/technical-plan.md",
    "templates/production-plan.md",
    "templates/proposal.md",
    "templates/review.md",
    "templates/submission-brief.md",
    "agents/context-curator.md",
    "agents/creative-director.md",
    "agents/technical-producer.md",
    "agents/proposal-editor.md",
    "agents/gate-reviewer.md",
    "rubrics/grounding-gate.md",
    "rubrics/capability-gate.md",
    "rubrics/proposal-gate.md",
    "rubrics/submission-gate.md",
    "adapters/codex.md",
    "adapters/claude-code.md",
]

STARTER_OUTPUTS = {
    "templates/dossier.md": "dossier.md",
    "templates/brief.md": "brief.md",
}

PROPOSAL_FILES = [
    "dossier.md",
    "brief.md",
    "submission-brief.md",
    "research.md",
    "art-spec.md",
    "technical-plan.md",
    "production-plan.md",
    "review.md",
    "proposal.md",
]

REVIEW_SOURCE_FILES = [
    "dossier.md",
    "brief.md",
    "submission-brief.md",
    "research.md",
    "art-spec.md",
    "technical-plan.md",
    "production-plan.md",
]

PROPOSAL_SOURCE_FILES = [
    *REVIEW_SOURCE_FILES,
    "review.md",
]


@dataclass(frozen=True)
class HarnessManifest:
    kit_version: str = KIT_VERSION
    layout_version: int = LAYOUT_VERSION
    workspace_model: str = WORKSPACE_MODEL
