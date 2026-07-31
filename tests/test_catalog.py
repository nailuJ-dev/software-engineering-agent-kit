from __future__ import annotations

import json
import unittest
from pathlib import Path

from secure_kit.catalog import load_catalog

ROOT = Path(__file__).resolve().parents[1]

EXPECTED_AGENTS = {
    "repository-explorer",
    "product-analyst",
    "system-architect",
    "threat-modeler",
    "implementation-worker",
    "test-engineer",
    "security-reviewer",
    "reliability-reviewer",
    "release-manager",
    "compliance-reviewer",
    "embedded-rust-reviewer",
}

EXPECTED_SKILLS = {
    "framing-software-projects",
    "auditing-codebase-baselines",
    "classifying-software-criticality",
    "classifying-sensitive-data",
    "choosing-software-architecture",
    "designing-distributed-systems",
    "writing-architecture-decisions",
    "designing-data-models",
    "designing-api-contracts",
    "modeling-software-threats",
    "designing-access-control",
    "implementing-with-tdd",
    "reviewing-code-changes",
    "reviewing-security-changes",
    "securing-software-supply-chains",
    "building-secure-ci-cd",
    "designing-observability",
    "testing-backup-restoration",
    "preparing-secure-releases",
    "responding-to-security-incidents",
    "preparing-commercial-software",
    "building-embedded-rust",
}


class CatalogTests(unittest.TestCase):
    def test_catalog_has_expected_agents_and_skills(self) -> None:
        catalog = load_catalog(ROOT)
        self.assertEqual(set(catalog.agents), EXPECTED_AGENTS)
        self.assertEqual(set(catalog.skills), EXPECTED_SKILLS)

    def test_every_bundle_references_existing_items(self) -> None:
        catalog = load_catalog(ROOT)
        for bundle_name, bundle in catalog.bundles.items():
            with self.subTest(bundle=bundle_name):
                self.assertTrue(set(bundle.agents) <= set(catalog.agents))
                self.assertTrue(set(bundle.skills) <= set(catalog.skills))

    def test_public_catalog_files_are_valid_json(self) -> None:
        for name in ("agents.json", "skills.json", "bundles.json"):
            payload = json.loads((ROOT / "catalog" / name).read_text(encoding="utf-8"))
            self.assertIsInstance(payload, dict)


if __name__ == "__main__":
    unittest.main()
