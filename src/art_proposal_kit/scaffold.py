from __future__ import annotations

import json
import shutil
from dataclasses import asdict
from pathlib import Path
from typing import Any

from .manifest import ADAPTERS, HarnessManifest, STARTER_OUTPUTS
from .paths import harness_template, workspace_harness


class InitError(RuntimeError):
    pass


def _copy_resource_tree(source: Any, destination: Path, overwrite: bool = False) -> None:
    if source.is_dir():
        destination.mkdir(parents=True, exist_ok=True)
        for child in source.iterdir():
            _copy_resource_tree(child, destination / child.name, overwrite=overwrite)
        return

    if destination.exists() and not overwrite:
        raise InitError(f"Refusing to overwrite existing file: {destination}")

    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(source.read_bytes())


def _write_kit_json(harness_dir: Path) -> None:
    data = asdict(HarnessManifest())
    (harness_dir / "kit.json").write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def next_prompt(adapter: str) -> str:
    if adapter == "claude-code":
        return (
            "Use the local Art Proposal Kit. First read .art-proposal/constitution.md, "
            ".art-proposal/workflow.md, and .art-proposal/context-budget.md. Then follow "
            ".art-proposal/commands/art.intake.md for this workspace root and create or update "
            "dossier.md and brief.md."
        )

    return (
        "Please use Art Proposal Kit. Read .art-proposal/constitution.md, "
        ".art-proposal/workflow.md, and .art-proposal/context-budget.md first, then execute "
        ".art-proposal/commands/art.intake.md for this workspace root. Create or update "
        "dossier.md and brief.md."
    )


def init_workspace(root: Path, adapter: str = "codex", force: bool = False) -> dict[str, object]:
    root = root.resolve()
    if adapter not in ADAPTERS:
        raise InitError(f"Unknown adapter: {adapter}")

    harness_dir = workspace_harness(root)
    if harness_dir.exists() and not force:
        raise InitError("Workspace already contains .art-proposal/. Use --force to reinstall the harness.")

    if harness_dir.exists():
        if not harness_dir.is_dir():
            raise InitError(".art-proposal exists but is not a directory.")
        shutil.rmtree(harness_dir)

    _copy_resource_tree(harness_template(), harness_dir, overwrite=True)
    _write_kit_json(harness_dir)

    created: list[str] = []
    skipped: list[str] = []
    for template_rel, output_rel in STARTER_OUTPUTS.items():
        output_path = root / output_rel
        if output_path.exists():
            skipped.append(output_rel)
            continue
        source = harness_dir / template_rel
        output_path.write_bytes(source.read_bytes())
        created.append(output_rel)

    return {
        "workspace": str(root),
        "harness": str(harness_dir),
        "created": created,
        "skipped": skipped,
        "next_prompt": next_prompt(adapter),
    }
