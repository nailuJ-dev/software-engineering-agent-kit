# Installation

## Requirements

- Git
- Python 3.11 or later
- A target repository that you can review and modify

## Project-scoped installation

```bash
git clone https://github.com/nailuJ-dev/software-engineering-agent-kit.git
cd software-engineering-agent-kit
./secure-kit install /path/to/project --profile api-service --criticality C2
```

The installer writes selected custom agents to `.codex/agents`, skills to `.agents/skills`, five playbooks to `docs/software-engineering/orchestration`, a generated root `AGENTS.md`, `scripts/validate-agent-kit.py`, and `.software-engineering-kit.json` with file hashes.

Existing top-level `.codex`, `.agents`, `docs`, or `AGENTS.md` content is preserved. Conflicting writes fail unless `--force` is explicitly used. Review every generated change before committing it.

## Complete installation

```bash
./secure-kit install /path/to/project --profile generic --criticality C1 --all
```

## Inspect available content

```bash
./secure-kit list agents
./secure-kit list skills
./secure-kit list bundles
./secure-kit describe embedded-rust
```

## Validate this repository

```bash
./secure-kit validate
python -m unittest discover -s tests -v
python evals/run_static.py
bash scripts/verify.sh
```

## Validate an installed project

```bash
cd /path/to/project
python scripts/validate-agent-kit.py
```

## Uninstallation

The generated `.software-engineering-kit.json` manifest records installed files and hashes. Review the manifest and remove only files that still match their recorded hash. Do not delete or rewrite a merged `AGENTS.md` automatically without reviewing project-specific instructions.
