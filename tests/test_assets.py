from __future__ import annotations

import json
import tomllib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class AssetTests(unittest.TestCase):
    def test_agents_are_valid_narrow_toml(self) -> None:
        agents = sorted((ROOT / ".codex/agents").glob("*.toml"))
        self.assertEqual(len(agents), 11)
        for path in agents:
            with self.subTest(path=path.name):
                data = tomllib.loads(path.read_text(encoding="utf-8"))
                self.assertEqual(data["name"], path.stem)
                self.assertIn(data["sandbox_mode"], {"read-only", "workspace-write"})
                self.assertGreater(len(data["developer_instructions"]), 180)
                self.assertNotIn("model", data)

    def test_orchestrations_and_eval_scenarios_exist(self) -> None:
        self.assertEqual(len(list((ROOT / "orchestration").glob("*.md"))), 5)
        scenarios = sorted((ROOT / "evals/skills").glob("*.json"))
        self.assertEqual(len(scenarios), 22)
        for path in scenarios:
            payload = json.loads(path.read_text(encoding="utf-8"))
            self.assertGreaterEqual(len(payload["positive"]), 2)
            self.assertGreaterEqual(len(payload["negative"]), 1)
            self.assertGreaterEqual(len(payload["pressure"]), 1)

    def test_open_source_repository_files_exist(self) -> None:
        required = {
            "README.md", "LICENSE", "NOTICE", "CONTRIBUTING.md", "SECURITY.md",
            "CODE_OF_CONDUCT.md", "GOVERNANCE.md", "SUPPORT.md", "ROADMAP.md",
            "CHANGELOG.md", "CITATION.cff", ".github/workflows/ci.yml",
            ".github/pull_request_template.md", ".github/dependabot.yml",
        }
        missing = [name for name in required if not (ROOT / name).is_file()]
        self.assertEqual(missing, [])


if __name__ == "__main__":
    unittest.main()
