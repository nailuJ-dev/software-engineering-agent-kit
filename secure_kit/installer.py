from __future__ import annotations

import hashlib
import json
import shutil
import tempfile
from dataclasses import dataclass
from datetime import date
from pathlib import Path

from secure_kit.catalog import load_catalog


@dataclass(frozen=True, slots=True)
class InstallResult:
    target: Path
    files: tuple[Path, ...]
    agents: tuple[str, ...]
    skills: tuple[str, ...]


def _sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _selected(
    root: Path,
    profile: str,
    criticality: str,
    all_items: bool,
) -> tuple[list[str], list[str], list[str]]:
    catalog = load_catalog(root)
    if criticality not in catalog.criticality:
        raise ValueError("criticality must be C0, C1, C2, or C3")
    if all_items:
        orchestrations = {
            name for bundle in catalog.bundles.values() for name in bundle.orchestrations
        }
        return sorted(catalog.agents), sorted(catalog.skills), sorted(orchestrations)
    bundle = catalog.bundles.get(profile)
    if bundle is None:
        raise ValueError(f"unknown profile: {profile}")
    extra = catalog.criticality[criticality]
    return (
        sorted(set(bundle.agents) | set(extra["agents"])),
        sorted(set(bundle.skills) | set(extra["skills"])),
        sorted(bundle.orchestrations),
    )


def _agents_md(root: Path, agents: list[str], skills: list[str]) -> str:
    catalog = load_catalog(root)
    lines = [
        "# AGENTS.md — Secure Engineering Agent Kit",
        "",
        "## Operating contract",
        (
            "Inspect the repository and applicable nested AGENTS.md files before editing. "
            "Use the narrowest relevant skill. Keep reviewers read-only, isolate parallel "
            "writers, and verify the integrated tree before completion."
        ),
        "",
        "## Available custom agents",
    ]
    lines.extend(f"- `{name}`: {catalog.agents[name].description}" for name in agents)
    lines += ["", "## Available skills"]
    lines.extend(f"- `{name}`: {catalog.skills[name].description}" for name in skills)
    lines += [
        "",
        "## Evidence rules",
        "- Record exact commands and exit codes for checks claimed as executed.",
        "- Mark unavailable checks as NOT_EXECUTED with the reason and risk.",
        (
            "- Require human approval for production deployment, destructive operations, "
            "irreversible migrations, external communications, and risk acceptance."
        ),
        "- Never claim hardware validation without identified hardware and captured output.",
    ]
    return "\n".join(lines) + "\n"


def install_bundle(
    root: Path,
    target: Path,
    profile: str,
    criticality: str,
    all_items: bool = False,
    force: bool = False,
) -> InstallResult:
    root = root.resolve()
    target = target.resolve()
    target.mkdir(parents=True, exist_ok=True)
    manifest_path = target / ".software-engineering-kit.json"
    if manifest_path.exists() and not force:
        raise FileExistsError(f"kit already installed: {manifest_path}")

    agents, skills, orchestrations = _selected(root, profile, criticality, all_items)
    staged = Path(tempfile.mkdtemp(prefix=".secure-kit-", dir=target))
    installed_relatives: list[Path] = []
    try:
        for name in agents:
            source = root / ".codex/agents" / f"{name}.toml"
            destination = staged / ".codex/agents" / source.name
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, destination)

        for name in skills:
            source = root / ".agents/skills" / name
            destination = staged / ".agents/skills" / name
            shutil.copytree(source, destination)

        for name in orchestrations:
            source = root / "orchestration" / f"{name}.md"
            destination = staged / "docs/software-engineering/orchestration" / source.name
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, destination)

        validator = staged / "scripts/validate-agent-kit.py"
        validator.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(root / "assets/validate-installed.py", validator)
        validator.chmod(0o755)

        section = _agents_md(root, agents, skills)
        agents_path = target / "AGENTS.md"
        if agents_path.exists():
            current = agents_path.read_text(encoding="utf-8")
            if "# AGENTS.md — Secure Engineering Agent Kit" not in current:
                merged_agents = current.rstrip() + "\n\n" + section
            else:
                merged_agents = current
        else:
            merged_agents = section

        staged_files = sorted(path for path in staged.rglob("*") if path.is_file())
        conflicts: list[str] = []
        for source in staged_files:
            relative = source.relative_to(staged)
            destination = target / relative
            if destination.exists() and not force:
                conflicts.append(relative.as_posix())
        if conflicts:
            raise FileExistsError(
                "installation would overwrite: " + ", ".join(conflicts)
            )

        for source in staged_files:
            relative = source.relative_to(staged)
            destination = target / relative
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, destination)
            installed_relatives.append(relative)

        agents_path.write_text(merged_agents, encoding="utf-8")
        installed_relatives.append(Path("AGENTS.md"))

        manifest = {
            "schema_version": 1,
            "kit": "software-engineering-agent-kit",
            "version": "1.0.0",
            "installed_date": date.today().isoformat(),
            "profile": profile,
            "criticality": criticality,
            "all_items": all_items,
            "agents": agents,
            "skills": skills,
            "orchestrations": orchestrations,
            "files": [
                {
                    "path": relative.as_posix(),
                    "sha256": _sha(target / relative),
                }
                for relative in sorted(set(installed_relatives))
            ],
        }
        manifest_path.write_text(
            json.dumps(manifest, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )
        written = [target / relative for relative in installed_relatives] + [manifest_path]
    finally:
        shutil.rmtree(staged, ignore_errors=True)

    return InstallResult(
        target=target,
        files=tuple(written),
        agents=tuple(agents),
        skills=tuple(skills),
    )
