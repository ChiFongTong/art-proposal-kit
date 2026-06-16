from __future__ import annotations

from importlib import resources
from pathlib import Path
from typing import Iterable

PACKAGE_NAME = "art_proposal_kit"
HARNESS_DIR = ".art-proposal"


def harness_template() -> resources.abc.Traversable:
    return resources.files(PACKAGE_NAME).joinpath("harness_template", HARNESS_DIR)


def workspace_harness(root: Path) -> Path:
    return root / HARNESS_DIR


def workspace_file(root: Path, relative_path: str) -> Path:
    return root / relative_path


def existing_files(root: Path, relative_paths: Iterable[str]) -> list[str]:
    return [path for path in relative_paths if workspace_file(root, path).exists()]
