from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from secure_kit.installer import install_bundle

ROOT = Path(__file__).resolve().parents[1]


class InstallerTests(unittest.TestCase):
    def test_installs_profile_bundle_without_overwriting(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp)
            result = install_bundle(ROOT, target, profile="api-service", criticality="C2")
            self.assertGreater(len(result.files), 8)
            self.assertTrue((target / ".codex/agents/system-architect.toml").is_file())
            self.assertTrue((target / ".agents/skills/designing-api-contracts/SKILL.md").is_file())
            self.assertTrue((target / "scripts/validate-agent-kit.py").is_file())
            manifest = json.loads((target / ".software-engineering-kit.json").read_text())
            self.assertEqual(manifest["profile"], "api-service")
            with self.assertRaises(FileExistsError):
                install_bundle(ROOT, target, profile="api-service", criticality="C2")

    def test_all_items_installs_every_agent_and_skill(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp)
            install_bundle(ROOT, target, profile="generic", criticality="C1", all_items=True)
            self.assertEqual(len(list((target / ".codex/agents").glob("*.toml"))), 11)
            self.assertEqual(len(list((target / ".agents/skills").glob("*/SKILL.md"))), 22)


    def test_merges_with_existing_project_without_deleting_files(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp)
            (target / "docs").mkdir()
            (target / "docs/existing.md").write_text("keep me\n")
            (target / "AGENTS.md").write_text("# Existing rules\n")
            install_bundle(ROOT, target, profile="cli", criticality="C1")
            self.assertEqual((target / "docs/existing.md").read_text(), "keep me\n")
            agents_text = (target / "AGENTS.md").read_text()
            self.assertIn("# Existing rules", agents_text)
            self.assertIn("Secure Engineering Agent Kit", agents_text)


if __name__ == "__main__":
    unittest.main()
