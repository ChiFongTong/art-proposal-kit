from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

from . import __version__
from .manifest import PROPOSAL_SOURCE_FILES, REQUIRED_HARNESS_FILES, REVIEW_SOURCE_FILES
from .paths import workspace_harness


def _relative_harness_missing(root: Path) -> list[str]:
    harness_dir = workspace_harness(root)
    if not harness_dir.exists():
        return [".art-proposal"]
    missing = []
    for relative_path in REQUIRED_HARNESS_FILES:
        if not (harness_dir / relative_path).exists():
            missing.append(f".art-proposal/{relative_path}")
    return missing


def _newer_than(target: Path, sources: list[Path]) -> bool:
    if not target.exists():
        return False
    target_time = target.stat().st_mtime
    return any(source.exists() and source.stat().st_mtime > target_time for source in sources)


def _review_signals(review_path: Path) -> dict[str, bool]:
    if not review_path.exists():
        return {"blocked": False, "can_package": False}

    blocked = False
    can_package = False
    for raw_line in review_path.read_text(encoding="utf-8", errors="ignore").splitlines():
        line = raw_line.strip().lower()
        if "|" in line:
            continue
        if re.match(r"^(overall_status|status):\s*block\s*$", line):
            blocked = True
        if re.match(r"^can_package:\s*true\s*$", line):
            can_package = True
        if line == "yes":
            can_package = True
    return {"blocked": blocked, "can_package": can_package}


def inspect_workspace(root: Path) -> dict[str, Any]:
    root = root.resolve()
    missing_harness = _relative_harness_missing(root)
    harness_status = "pass"
    if ".art-proposal" in missing_harness:
        harness_status = "fail"
    elif missing_harness:
        harness_status = "warn"

    missing_proposal = [name for name in ["dossier.md", "brief.md"] if not (root / name).exists()]
    issues: list[dict[str, str]] = []
    if harness_status == "fail":
        issues.append({"severity": "error", "message": "Missing .art-proposal/. Run art-proposal init."})
    elif harness_status == "warn":
        issues.append({"severity": "warning", "message": "Harness is incomplete."})

    if missing_proposal:
        issues.append({"severity": "warning", "message": "Starter proposal files are missing."})

    review_path = root / "review.md"
    proposal_path = root / "proposal.md"
    review_stale = _newer_than(review_path, [root / name for name in REVIEW_SOURCE_FILES])
    proposal_stale = _newer_than(proposal_path, [root / name for name in PROPOSAL_SOURCE_FILES])
    review = _review_signals(review_path)

    stage = "unknown"
    next_command: str | None = None
    stage_missing = list(missing_proposal)

    if harness_status == "fail":
        stage = "unknown"
    elif missing_proposal:
        stage = "intake"
        next_command = "art.intake"
    elif not (root / "art-spec.md").exists():
        stage = "spec"
        next_command = "art.spec"
        stage_missing.append("art-spec.md")
    elif not (root / "technical-plan.md").exists() or not (root / "production-plan.md").exists():
        stage = "plan"
        next_command = "art.plan"
        for name in ["technical-plan.md", "production-plan.md"]:
            if not (root / name).exists():
                stage_missing.append(name)
    elif not review_path.exists() or review_stale:
        stage = "review"
        next_command = "art.review"
        if not review_path.exists():
            stage_missing.append("review.md")
    elif review["blocked"]:
        stage = "review"
        next_command = "art.review"
        issues.append({"severity": "warning", "message": "Review appears blocked; fix required actions before package."})
    elif review["can_package"] and (not proposal_path.exists() or proposal_stale):
        stage = "package"
        next_command = "art.package"
        if not proposal_path.exists():
            stage_missing.append("proposal.md")
    elif proposal_path.exists() and not proposal_stale:
        stage = "complete"
    else:
        stage = "review"
        next_command = "art.review"

    ok = not any(issue["severity"] == "error" for issue in issues)

    return {
        "ok": ok,
        "version": __version__,
        "cwd": str(root),
        "harness": {
            "status": harness_status,
            "missing": missing_harness,
        },
        "proposal": {
            "path": ".",
            "stage": stage,
            "missing": stage_missing,
            "stale": {
                "review": review_stale,
                "proposal": proposal_stale,
            },
            "nextCommand": next_command,
        },
        "issues": issues,
    }


def format_report(report: dict[str, Any]) -> str:
    lines = [
        "Art Proposal Kit check",
        f"Workspace: {report['cwd']}",
        f"Harness: {report['harness']['status']}",
        f"Stage: {report['proposal']['stage']}",
    ]
    if report["proposal"]["nextCommand"]:
        lines.append(f"Next command: {report['proposal']['nextCommand']}")
    if report["harness"]["missing"]:
        lines.append("Missing harness files:")
        lines.extend(f"  - {item}" for item in report["harness"]["missing"])
    if report["proposal"]["missing"]:
        lines.append("Missing proposal files:")
        lines.extend(f"  - {item}" for item in report["proposal"]["missing"])
    if report["proposal"]["stale"]["review"]:
        lines.append("Review is stale.")
    if report["proposal"]["stale"]["proposal"]:
        lines.append("Proposal package is stale.")
    if report["issues"]:
        lines.append("Issues:")
        lines.extend(f"  - [{issue['severity']}] {issue['message']}" for issue in report["issues"])
    return "\n".join(lines)


def to_json(report: dict[str, Any]) -> str:
    return json.dumps(report, ensure_ascii=False, indent=2)
