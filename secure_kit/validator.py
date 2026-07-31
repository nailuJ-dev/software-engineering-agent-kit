from __future__ import annotations

import json
import re
import tomllib
from dataclasses import dataclass
from pathlib import Path

from secure_kit.catalog import load_catalog


@dataclass(frozen=True, slots=True)
class Finding:
    severity: str
    code: str
    path: str
    message: str


@dataclass(frozen=True, slots=True)
class Report:
    findings: tuple[Finding, ...]

    @property
    def ok(self) -> bool:
        return not any(item.severity == "error" for item in self.findings)


FRONT = re.compile(
    r"^---\nname: ([a-z0-9-]+)\ndescription: (.+)\n---\n",
    re.DOTALL,
)


def validate_kit(root: Path) -> Report:
    root = root.resolve()
    findings: list[Finding] = []
    try:
        catalog = load_catalog(root)
    except Exception as exc:
        return Report((Finding("error", "CATALOG", "catalog", str(exc)),))
    for name, item in catalog.agents.items():
        path = root / item.path
        try:
            data = tomllib.loads(path.read_text(encoding="utf-8"))
            required = {"name", "description", "sandbox_mode", "developer_instructions"}
            if not required <= set(data):
                raise ValueError("missing required fields")
            if data["name"] != name:
                raise ValueError("name does not match filename")
            if "model" in data:
                raise ValueError("agent must not pin a model")
        except Exception as exc:
            findings.append(Finding("error", "AGENT_TOML", item.path, str(exc)))
    for name, item in catalog.skills.items():
        path = root / item.path
        try:
            text = path.read_text(encoding="utf-8")
        except OSError as exc:
            findings.append(Finding("error", "SKILL_MISSING", item.path, str(exc)))
            continue
        match = FRONT.match(text)
        if not match or match.group(1) != name or not match.group(2).startswith("Use when"):
            findings.append(
                Finding(
                    "error",
                    "SKILL_FRONTMATTER",
                    item.path,
                    "invalid name or discovery description",
                )
            )
        words = len(text.split())
        if words > 520:
            findings.append(
                Finding(
                    "error",
                    "SKILL_WORD_BUDGET",
                    item.path,
                    f"{words} words exceeds 520",
                )
            )
        if "{{" in text or re.search(r"\b(TBD|TODO|implement later)\b", text, re.I):
            findings.append(
                Finding(
                    "error",
                    "UNRESOLVED_PLACEHOLDER",
                    item.path,
                    "placeholder or deferred content found",
                )
            )
    for name, bundle in catalog.bundles.items():
        missing_agents = set(bundle.agents) - set(catalog.agents)
        missing_skills = set(bundle.skills) - set(catalog.skills)
        if missing_agents or missing_skills:
            findings.append(
                Finding(
                    "error",
                    "BUNDLE_REFERENCE",
                    f"catalog/bundles.json#{name}",
                    f"missing agents={sorted(missing_agents)} skills={sorted(missing_skills)}",
                )
            )
    for scenario in sorted((root / "evals/skills").glob("*.json")):
        try:
            payload = json.loads(scenario.read_text(encoding="utf-8"))
            if (
                payload["skill"] not in catalog.skills
                or not payload["positive"]
                or not payload["negative"]
                or not payload["pressure"]
            ):
                raise ValueError("incomplete scenario")
        except Exception as exc:
            findings.append(
                Finding(
                    "error",
                    "EVAL_SCENARIO",
                    scenario.relative_to(root).as_posix(),
                    str(exc),
                )
            )
    return Report(tuple(findings))
