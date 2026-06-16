from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from art_proposal_kit.command_registry import command_registry
from art_proposal_kit.paths import harness_template


class CommandRegistryTests(unittest.TestCase):
    def test_registry_contains_required_commands_and_files_exist(self) -> None:
        commands = command_registry()
        names = {command["name"] for command in commands}
        self.assertEqual(
            names,
            {
                "art.init",
                "art.check",
                "art.intake",
                "art.ingest",
                "art.clarify",
                "art.spec",
                "art.plan",
                "art.review",
                "art.package",
            },
        )

        template = harness_template()
        for command in commands:
            relative = str(command["file"]).removeprefix(".art-proposal/")
            self.assertTrue(template.joinpath(relative).is_file(), command["file"])


if __name__ == "__main__":
    unittest.main()
