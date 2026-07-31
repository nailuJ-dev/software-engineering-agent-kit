from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OWNER = "nailuJ-dev"
REPOSITORY = "software-engineering-agent-kit"
DISPLAY_NAME = "Julian Buzaré"
REPO_URL = f"https://github.com/{OWNER}/{REPOSITORY}"


class PublicationMetadataTests(unittest.TestCase):
    def test_repository_has_maintainer_guidance_and_codeowners(self) -> None:
        self.assertTrue((ROOT / "AGENTS.md").is_file())
        self.assertTrue((ROOT / ".github/CODEOWNERS").is_file())

    def test_public_metadata_uses_real_owner_and_repository(self) -> None:
        required_files = [
            "README.md",
            "NOTICE",
            "SECURITY.md",
            "SUPPORT.md",
            "CITATION.cff",
            "pyproject.toml",
            "docs/INSTALLATION.md",
            ".github/ISSUE_TEMPLATE/config.yml",
        ]
        corpus = "\n".join((ROOT / name).read_text(encoding="utf-8") for name in required_files)
        self.assertIn(DISPLAY_NAME, corpus)
        self.assertIn(REPO_URL, corpus)
        for placeholder in ("your-org", "YOUR-ORG", "YOUR_GITHUB_HANDLE", "Community maintainers"):
            self.assertNotIn(placeholder, corpus)

    def test_readme_has_complete_public_project_sections(self) -> None:
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        required_headings = {
            "## Why this kit exists",
            "## What you get",
            "## Quick start",
            "## Architecture",
            "## Agent catalog",
            "## Skill catalog",
            "## Security model",
            "## Contributing",
            "## License",
        }
        for heading in required_headings:
            self.assertIn(heading, readme)
        self.assertRegex(readme, re.compile(r"11\s+agents", re.IGNORECASE))
        self.assertRegex(readme, re.compile(r"22\s+skills", re.IGNORECASE))
        self.assertRegex(readme, re.compile(r"5\s+(orchestration|playbook)", re.IGNORECASE))

    def test_release_workflow_and_publishing_guide_exist(self) -> None:
        self.assertTrue((ROOT / ".github/workflows/release.yml").is_file())
        self.assertTrue((ROOT / "PUBLISHING.md").is_file())
        workflow = (ROOT / ".github/workflows/release.yml").read_text(encoding="utf-8")
        self.assertIn("scripts/package.sh", workflow)
        self.assertIn("softprops/action-gh-release", workflow)


if __name__ == "__main__":
    unittest.main()
