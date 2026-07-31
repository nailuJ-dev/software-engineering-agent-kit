from __future__ import annotations

import argparse
import json
import sys
from dataclasses import asdict
from pathlib import Path

from secure_kit.catalog import load_catalog
from secure_kit.installer import install_bundle
from secure_kit.validator import validate_kit

ROOT = Path(__file__).resolve().parents[1]


def parser() -> argparse.ArgumentParser:
    result = argparse.ArgumentParser(
        prog="secure-kit",
        description="Install and validate secure Codex agents and skills.",
    )
    result.add_argument("--json", action="store_true", dest="json_output")
    sub = result.add_subparsers(dest="command", required=True)
    listing = sub.add_parser("list")
    listing.add_argument("kind", choices=("agents", "skills", "bundles"))
    describe = sub.add_parser("describe")
    describe.add_argument("kind", choices=("agent", "skill", "bundle"))
    describe.add_argument("name")
    install = sub.add_parser("install")
    install.add_argument("target", type=Path)
    install.add_argument("--profile", default="generic")
    install.add_argument(
        "--criticality", choices=("C0", "C1", "C2", "C3"), default="C1"
    )
    install.add_argument("--all", action="store_true", dest="all_items")
    install.add_argument("--force", action="store_true")
    validate = sub.add_parser("validate")
    validate.add_argument("path", nargs="?", type=Path, default=ROOT)
    return result


def _print(payload: object, as_json: bool) -> None:
    if as_json:
        print(json.dumps(payload, indent=2, sort_keys=True, ensure_ascii=False))
    elif isinstance(payload, list):
        print("\n".join(str(item) for item in payload))
    elif isinstance(payload, dict):
        for key, value in payload.items():
            print(f"{key}: {value}")
    else:
        print(payload)


def main(argv: list[str] | None = None) -> int:
    args = parser().parse_args(argv)
    try:
        catalog = load_catalog(ROOT)
        if args.command == "list":
            source = {
                "agents": catalog.agents,
                "skills": catalog.skills,
                "bundles": catalog.bundles,
            }[args.kind]
            _print(sorted(source), args.json_output)
            return 0
        if args.command == "describe":
            source = {
                "agent": catalog.agents,
                "skill": catalog.skills,
                "bundle": catalog.bundles,
            }[args.kind]
            item = source.get(args.name)
            if item is None:
                raise ValueError(f"unknown {args.kind}: {args.name}")
            _print(asdict(item), args.json_output)
            return 0
        if args.command == "install":
            result = install_bundle(
                ROOT,
                args.target,
                args.profile,
                args.criticality,
                args.all_items,
                args.force,
            )
            _print(
                {
                    "status": "installed",
                    "target": str(result.target),
                    "agents": len(result.agents),
                    "skills": len(result.skills),
                    "files": len(result.files),
                },
                args.json_output,
            )
            return 0
        if args.command == "validate":
            report = validate_kit(args.path)
            payload = {
                "status": "valid" if report.ok else "invalid",
                "findings": [asdict(item) for item in report.findings],
            }
            _print(payload, args.json_output)
            return 0 if report.ok else 1
    except (OSError, ValueError, FileExistsError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
