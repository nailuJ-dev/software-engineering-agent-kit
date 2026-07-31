from __future__ import annotations

import unittest
from pathlib import Path

from secure_kit.validator import validate_kit

ROOT = Path(__file__).resolve().parents[1]


class ValidatorTests(unittest.TestCase):
    def test_repository_is_valid(self) -> None:
        report = validate_kit(ROOT)
        self.assertTrue(report.ok, "\n".join(f"{f.code}: {f.message}" for f in report.findings))

    def test_no_skill_exceeds_word_budget_or_uses_invalid_frontmatter(self) -> None:
        report = validate_kit(ROOT)
        blocked = {"SKILL_FRONTMATTER", "SKILL_WORD_BUDGET", "UNRESOLVED_PLACEHOLDER"}
        self.assertFalse([f for f in report.findings if f.code in blocked])


if __name__ == "__main__":
    unittest.main()
