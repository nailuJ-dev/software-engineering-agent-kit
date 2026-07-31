from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Mapping


@dataclass(frozen=True, slots=True)
class Item:
    id: str
    path: str
    description: str
    metadata: Mapping[str, object]


@dataclass(frozen=True, slots=True)
class Bundle:
    id: str
    description: str
    agents: tuple[str, ...]
    skills: tuple[str, ...]
    orchestrations: tuple[str, ...]


@dataclass(frozen=True, slots=True)
class Catalog:
    agents: Mapping[str, Item]
    skills: Mapping[str, Item]
    bundles: Mapping[str, Bundle]
    criticality: Mapping[str, Mapping[str, tuple[str, ...]]]


def _read(root: Path, name: str) -> dict[str, object]:
    return json.loads((root / "catalog" / name).read_text(encoding="utf-8"))


def load_catalog(root: Path) -> Catalog:
    root = root.resolve()
    raw_agents = _read(root, "agents.json")
    raw_skills = _read(root, "skills.json")
    raw_bundles = _read(root, "bundles.json")
    agents = {
        key: Item(key, str(value["path"]), str(value["description"]), value)
        for key, value in raw_agents.items()
    }
    skills = {
        key: Item(key, str(value["path"]), str(value["description"]), value)
        for key, value in raw_skills.items()
    }
    criticality_raw = raw_bundles.pop("_criticality")
    bundles = {
        key: Bundle(
            id=key,
            description=str(value["description"]),
            agents=tuple(value["agents"]),
            skills=tuple(value["skills"]),
            orchestrations=tuple(value["orchestrations"]),
        )
        for key, value in raw_bundles.items()
    }
    criticality = {
        key: {"agents": tuple(value["agents"]), "skills": tuple(value["skills"])}
        for key, value in criticality_raw.items()
    }
    return Catalog(agents=agents, skills=skills, bundles=bundles, criticality=criticality)
