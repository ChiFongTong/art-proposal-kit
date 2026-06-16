from __future__ import annotations

import os
import sys
import shutil
import unittest
import uuid
from contextlib import contextmanager
from pathlib import Path
from typing import Iterator

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from art_proposal_kit.check import inspect_workspace, to_json
from art_proposal_kit.scaffold import init_workspace


class CheckTests(unittest.TestCase):
    @contextmanager
    def workspace_tmp(self) -> Iterator[str]:
        root = ROOT / ".test-tmp" / f"workspace-{uuid.uuid4().hex}"
        root.mkdir(parents=True)
        try:
            yield str(root)
        finally:
            shutil.rmtree(root, ignore_errors=True)

    def test_missing_harness_is_error(self) -> None:
        with self.workspace_tmp() as tmp:
            report = inspect_workspace(Path(tmp))

            self.assertFalse(report["ok"])
            self.assertEqual(report["harness"]["status"], "fail")
            self.assertIn(".art-proposal", report["harness"]["missing"])

    def test_initialized_workspace_suggests_spec(self) -> None:
        with self.workspace_tmp() as tmp:
            root = Path(tmp)
            init_workspace(root)
            report = inspect_workspace(root)

            self.assertTrue(report["ok"])
            self.assertEqual(report["proposal"]["path"], ".")
            self.assertEqual(report["proposal"]["stage"], "spec")
            self.assertEqual(report["proposal"]["nextCommand"], "art.spec")
            self.assertIn("art-spec.md", report["proposal"]["missing"])
            self.assertTrue(to_json(report).startswith("{"))

    def test_stale_review_suggests_review(self) -> None:
        with self.workspace_tmp() as tmp:
            root = Path(tmp)
            init_workspace(root)
            for name in ["art-spec.md", "technical-plan.md", "production-plan.md", "review.md"]:
                (root / name).write_text(f"{name}\n", encoding="utf-8")

            old = 1000
            new = 2000
            os.utime(root / "review.md", (old, old))
            os.utime(root / "art-spec.md", (new, new))

            report = inspect_workspace(root)

            self.assertEqual(report["proposal"]["stage"], "review")
            self.assertTrue(report["proposal"]["stale"]["review"])
            self.assertEqual(report["proposal"]["nextCommand"], "art.review")

    def test_package_when_review_allows_and_proposal_missing(self) -> None:
        with self.workspace_tmp() as tmp:
            root = Path(tmp)
            init_workspace(root)
            for name in ["art-spec.md", "technical-plan.md", "production-plan.md"]:
                (root / name).write_text(f"{name}\n", encoding="utf-8")
            (root / "review.md").write_text("can_package: true\n", encoding="utf-8")

            report = inspect_workspace(root)

            self.assertEqual(report["proposal"]["stage"], "package")
            self.assertEqual(report["proposal"]["nextCommand"], "art.package")
            self.assertIn("proposal.md", report["proposal"]["missing"])

    def test_blocked_review_does_not_package(self) -> None:
        with self.workspace_tmp() as tmp:
            root = Path(tmp)
            init_workspace(root)
            for name in ["art-spec.md", "technical-plan.md", "production-plan.md"]:
                (root / name).write_text(f"{name}\n", encoding="utf-8")
            (root / "review.md").write_text("status: block\ncan_package: true\n", encoding="utf-8")

            report = inspect_workspace(root)

            self.assertEqual(report["proposal"]["stage"], "review")
            self.assertEqual(report["proposal"]["nextCommand"], "art.review")


if __name__ == "__main__":
    unittest.main()
