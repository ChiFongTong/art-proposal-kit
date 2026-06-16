from __future__ import annotations

import sys
import shutil
import unittest
import uuid
from contextlib import contextmanager
from pathlib import Path
from typing import Iterator

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from art_proposal_kit.scaffold import InitError, init_workspace


class ScaffoldTests(unittest.TestCase):
    @contextmanager
    def workspace_tmp(self) -> Iterator[str]:
        root = ROOT / ".test-tmp" / f"workspace-{uuid.uuid4().hex}"
        root.mkdir(parents=True)
        try:
            yield str(root)
        finally:
            shutil.rmtree(root, ignore_errors=True)

    def test_init_creates_root_level_workspace(self) -> None:
        with self.workspace_tmp() as tmp:
            root = Path(tmp)
            result = init_workspace(root, adapter="codex")

            self.assertTrue((root / ".art-proposal").is_dir())
            self.assertTrue((root / ".art-proposal" / "kit.json").is_file())
            self.assertTrue((root / "dossier.md").is_file())
            self.assertTrue((root / "brief.md").is_file())
            self.assertFalse((root / "proposal").exists())
            self.assertFalse((root / "proposals").exists())
            self.assertEqual(sorted(result["created"]), ["brief.md", "dossier.md"])

    def test_init_refuses_existing_harness_by_default(self) -> None:
        with self.workspace_tmp() as tmp:
            root = Path(tmp)
            init_workspace(root)

            with self.assertRaises(InitError):
                init_workspace(root)

    def test_force_reinstalls_harness_without_overwriting_proposal_files(self) -> None:
        with self.workspace_tmp() as tmp:
            root = Path(tmp)
            init_workspace(root)
            dossier = root / "dossier.md"
            dossier.write_text("custom dossier\n", encoding="utf-8")
            extra = root / ".art-proposal" / "extra.txt"
            extra.write_text("remove me\n", encoding="utf-8")

            result = init_workspace(root, force=True)

            self.assertEqual(dossier.read_text(encoding="utf-8"), "custom dossier\n")
            self.assertFalse(extra.exists())
            self.assertEqual(sorted(result["skipped"]), ["brief.md", "dossier.md"])


if __name__ == "__main__":
    unittest.main()
