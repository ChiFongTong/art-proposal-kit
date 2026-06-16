from __future__ import annotations

import json
import shutil
import sys
import tomllib
import unittest
import uuid
from contextlib import contextmanager
from pathlib import Path
from typing import Iterator

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

import art_proposal_kit
from art_proposal_kit.check import inspect_workspace, to_json
from art_proposal_kit.manifest import KIT_VERSION
from art_proposal_kit.paths import harness_template
from art_proposal_kit.scaffold import init_workspace


class VersionResourceTests(unittest.TestCase):
    @contextmanager
    def workspace_tmp(self) -> Iterator[Path]:
        root = ROOT / ".test-tmp" / f"workspace-{uuid.uuid4().hex}"
        root.mkdir(parents=True)
        try:
            yield root
        finally:
            shutil.rmtree(root, ignore_errors=True)

    def test_version_metadata_is_synchronized(self) -> None:
        pyproject = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))

        self.assertEqual(pyproject["project"]["version"], "0.0.1")
        self.assertEqual(art_proposal_kit.__version__, "0.0.1")
        self.assertEqual(KIT_VERSION, "0.0.1")

    def test_bundled_harness_resources_exist(self) -> None:
        template = harness_template()
        required = [
            "kit.json",
            "constitution.md",
            "context-budget.md",
            "commands/art.init.md",
            "templates/dossier.md",
            "templates/brief.md",
        ]

        for relative_path in required:
            self.assertTrue(template.joinpath(relative_path).is_file(), relative_path)

    def test_bundled_and_initialized_kit_json_use_current_version(self) -> None:
        bundled = json.loads(harness_template().joinpath("kit.json").read_text(encoding="utf-8"))
        self.assertEqual(bundled["kit_version"], "0.0.1")
        self.assertNotIn("layout_version", bundled)

        with self.workspace_tmp() as root:
            init_workspace(root)
            initialized = json.loads((root / ".art-proposal" / "kit.json").read_text(encoding="utf-8"))

        self.assertEqual(initialized["kit_version"], "0.0.1")
        self.assertNotIn("layout_version", initialized)

    def test_check_json_reports_current_version(self) -> None:
        with self.workspace_tmp() as root:
            init_workspace(root)
            report = inspect_workspace(root)

        payload = json.loads(to_json(report))
        self.assertEqual(payload["version"], "0.0.1")

    def test_public_docs_do_not_use_stale_version_labels(self) -> None:
        paths = [ROOT / "README.md"]
        harness_root = Path("src/art_proposal_kit/harness_template/.art-proposal")
        paths.extend((ROOT / harness_root).rglob("*.md"))
        paths.append(ROOT / harness_root / "kit.json")

        for path in paths:
            text = path.read_text(encoding="utf-8")
            self.assertNotIn("Art Proposal Kit v2", text, str(path))
            self.assertNotIn("2.0.0", text, str(path))


if __name__ == "__main__":
    unittest.main()
