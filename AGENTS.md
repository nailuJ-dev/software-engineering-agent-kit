# AGENTS.md — Secure Engineering Agent Kit

## Purpose

This repository maintains reusable Codex agents, skills, orchestration playbooks, installation tooling, and evaluation fixtures for secure software engineering.

## Repository map

- `.codex/agents/`: narrow custom agent definitions.
- `.agents/skills/`: reusable engineering skills.
- `catalog/`: machine-readable agent, skill, and bundle catalogs.
- `orchestration/`: multi-agent workflow playbooks.
- `secure_kit/`: installer, validator, catalog loader, and CLI.
- `evals/`: deterministic fixtures and live evaluation protocols.
- `tests/`: unit and integration tests.
- `docs/`: user and maintainer documentation.

## Required workflow

- Use test-first development for behavior changes.
- Keep agents narrow and least-privileged.
- Add positive, negative, and pressure fixtures for every new skill.
- Do not weaken validation to make a fixture pass.
- Do not claim live Codex behavior without recorded runtime evidence.
- Do not claim embedded hardware validation without evidence from identified hardware.

## Required verification

Run before declaring a change complete:

```bash
python -m unittest discover -s tests -v
python evals/run_static.py
./secure-kit validate
bash scripts/verify.sh
```

Report failed and unavailable checks explicitly.

## Compatibility

- Preserve catalog schema compatibility within major version 1.
- Treat agent names, skill names, bundle identifiers, manifest fields, and CLI commands as public interfaces.
- Document breaking changes in `CHANGELOG.md`.
- Update the relevant catalog whenever an agent, skill, or bundle changes.

## Security

- Never commit credentials, private source code, customer data, or internal URLs.
- Security, reliability, compliance, and release reviewers remain read-only.
- Installation must not overwrite existing project files without explicit authorization.
- Report vulnerabilities according to `SECURITY.md`.
