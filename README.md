<p align="center">
  <img src="assets/software-engineering-agent-kit.svg" alt="Secure Engineering Agent Kit" width="760">
</p>

<p align="center">
  <strong>Production-grade Codex agents, skills, and orchestration playbooks for secure software delivery.</strong>
</p>

<p align="center">
  <a href="https://github.com/nailuJ-dev/software-engineering-agent-kit/actions/workflows/ci.yml"><img alt="CI" src="https://img.shields.io/github/actions/workflow/status/nailuJ-dev/software-engineering-agent-kit/ci.yml?branch=main&label=CI&logo=github"></a>
  <a href="https://github.com/nailuJ-dev/software-engineering-agent-kit/releases"><img alt="Release" src="https://img.shields.io/github/v/release/nailuJ-dev/software-engineering-agent-kit?display_name=tag&sort=semver"></a>
  <a href="LICENSE"><img alt="License" src="https://img.shields.io/github/license/nailuJ-dev/software-engineering-agent-kit"></a>
  <img alt="Python" src="https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white">
  <img alt="Agents" src="https://img.shields.io/badge/agents-11-6f42c1">
  <img alt="Skills" src="https://img.shields.io/badge/skills-22-0969da">
  <img alt="Playbooks" src="https://img.shields.io/badge/playbooks-5-1a7f37">
</p>

<p align="center">
  <a href="#quick-start">Quick start</a> ·
  <a href="#what-you-get">Contents</a> ·
  <a href="#architecture">Architecture</a> ·
  <a href="docs/CATALOG.md">Catalog</a> ·
  <a href="CONTRIBUTING.md">Contributing</a>
</p>

> [!IMPORTANT]
> This is an independent open-source project maintained by **Julian Buzaré** and contributors. It is not affiliated with, endorsed by, or sponsored by OpenAI.

## Why this kit exists

Coding agents are most useful when the safe engineering path is explicit. This kit turns secure software delivery practices into reusable, repository-scoped instructions that Codex-compatible runtimes can discover and apply.

Instead of relying on one oversized prompt, a project gets:

- narrow agents with clearly bounded responsibilities and least-privileged sandboxes;
- skills that encode repeatable engineering methods and decision criteria;
- orchestration playbooks for multi-agent workflows;
- profile-aware bundles matched to the type and criticality of the software;
- deterministic validation and evaluation fixtures;
- an installer that merges with an existing repository without silently replacing its rules.

The operating principle is simple: **document the safe path, automate objective checks, record evidence, and keep human approval for consequential decisions.**

## What you get

| Component | Count | Purpose |
|---|---:|---|
| Custom agents | **11 agents** | Specialized roles for architecture, security, testing, reliability, release, compliance, implementation, and repository analysis |
| Reusable skills | **22 skills** | Triggerable methods for system design, threat modeling, TDD, CI/CD, release readiness, incidents, embedded Rust, and more |
| Orchestration playbooks | **5 playbooks** | Feature delivery, architecture review, parallel review, secure release, and incident response |
| Profile bundles | **15 profiles** | Curated agent and skill selections for common software types |
| Criticality overlays | **C0–C3** | Proportionate controls from prototypes to regulated or high-assurance systems |
| Evaluation fixtures | **22 suites** | Positive, negative, and pressure scenarios for skill discovery and application |

Supported profiles:

```text
ai-application     api-service       b2b-saas          cli
 data-pipeline      desktop-app       edge-worker       embedded-rust
 event-service      generic           library-sdk       mobile-app
 realtime-service  static-web        worker
```

## Quick start

### 1. Clone the kit

```bash
git clone https://github.com/nailuJ-dev/software-engineering-agent-kit.git
cd software-engineering-agent-kit
```

### 2. Inspect available bundles

```bash
./secure-kit list bundles
./secure-kit describe api-service
```

### 3. Install a project-scoped bundle

```bash
./secure-kit install ../orders-api \
  --profile api-service \
  --criticality C2
```

The installer adds selected assets to the target repository:

```text
AGENTS.md
.codex/agents/*.toml
.agents/skills/*/SKILL.md
docs/software-engineering/orchestration/*.md
scripts/validate-agent-kit.py
.software-engineering-kit.json
```

Existing project files are preserved. The installer refuses conflicting writes unless `--force` is explicitly supplied.

### 4. Review and validate the installation

```bash
cd ../orders-api
git diff -- AGENTS.md .codex .agents docs/software-engineering scripts
python scripts/validate-agent-kit.py
```

### Install everything

```bash
./secure-kit install ../my-project \
  --profile generic \
  --criticality C1 \
  --all
```

### Embedded Rust example

```bash
./secure-kit install ../sensor-firmware \
  --profile embedded-rust \
  --criticality C2
```

The embedded bundle includes explicit evidence requirements for target compilation, flash, boot, timing, memory budgets, and hardware-in-the-loop checks. Unexecuted hardware checks must remain reported as `NOT_EXECUTED`.

## Architecture

```mermaid
flowchart LR
    U[Project request] --> P[Profile + criticality]
    P --> C[Machine-readable catalog]
    C --> A[Selected agents]
    C --> S[Selected skills]
    C --> O[Orchestration playbooks]
    A --> I[Non-destructive installer]
    S --> I
    O --> I
    I --> R[Target repository]
    R --> V[Static validation]
    R --> X[Live Codex evaluation]
```

Repository layout:

```text
.codex/agents/          narrow custom agent definitions
.agents/skills/         reusable skills with SKILL.md entrypoints
catalog/                machine-readable agents, skills, and bundles
orchestration/          multi-agent workflow playbooks
secure_kit/             installer, validator, catalog loader, and CLI
evals/                  deterministic and live evaluation protocols
tests/                  unit and integration tests
docs/                   installation, catalog, orchestration, evaluation
```

## Agent catalog

| Agent | Mode | Responsibility |
|---|---|---|
| `repository-explorer` | Read-only | Maps unfamiliar repositories and establishes a verified baseline |
| `product-analyst` | Read-only | Converts requests into requirements, non-goals, risks, and acceptance criteria |
| `system-architect` | Read-only | Compares architecture options and writes proportionate designs and ADRs |
| `threat-modeler` | Read-only | Analyzes assets, trust boundaries, abuse cases, and security requirements |
| `implementation-worker` | Workspace write | Implements one bounded task using tests and minimal diffs |
| `test-engineer` | Read-only | Designs unit, integration, contract, resilience, and performance tests |
| `security-reviewer` | Read-only | Reviews code and configuration for exploitable regressions and supply-chain risk |
| `reliability-reviewer` | Read-only | Reviews resilience, observability, recovery, capacity, and degradation |
| `release-manager` | Read-only | Produces evidence-based release readiness decisions without deploying |
| `compliance-reviewer` | Read-only | Checks privacy, accessibility, licensing, support, and lifecycle evidence |
| `embedded-rust-reviewer` | Read-only | Reviews firmware and embedded Linux work for memory, timing, concurrency, and update safety |

Full definitions live in [`.codex/agents`](.codex/agents) and the machine-readable source of truth is [`catalog/agents.json`](catalog/agents.json).

## Skill catalog

The 22 skills are grouped below by the engineering decision they support.

<details>
<summary><strong>Discovery and framing</strong></summary>

- `framing-software-projects`
- `auditing-codebase-baselines`
- `classifying-software-criticality`
- `classifying-sensitive-data`

</details>

<details>
<summary><strong>Architecture and contracts</strong></summary>

- `choosing-software-architecture`
- `designing-distributed-systems`
- `writing-architecture-decisions`
- `designing-data-models`
- `designing-api-contracts`
- `designing-access-control`

</details>

<details>
<summary><strong>Security and supply chain</strong></summary>

- `modeling-software-threats`
- `reviewing-security-changes`
- `securing-software-supply-chains`
- `building-secure-ci-cd`
- `responding-to-security-incidents`

</details>

<details>
<summary><strong>Implementation and assurance</strong></summary>

- `implementing-with-tdd`
- `reviewing-code-changes`
- `designing-observability`
- `testing-backup-restoration`

</details>

<details>
<summary><strong>Delivery and specialized systems</strong></summary>

- `preparing-secure-releases`
- `preparing-commercial-software`
- `building-embedded-rust`

</details>

See [`docs/CATALOG.md`](docs/CATALOG.md) or run:

```bash
./secure-kit list agents
./secure-kit list skills
./secure-kit list bundles
```

## Orchestration playbooks

| Playbook | Typical flow |
|---|---|
| `feature-delivery` | Explore → frame → design → threat model → implement → test → review → release decision |
| `architecture-review` | Baseline → options → design review → threat analysis → ADR |
| `parallel-review` | Independent technical, security, reliability, and test reviews with integrated verification |
| `secure-release` | Fresh tests → security evidence → recovery evidence → compliance evidence → go/no-go |
| `incident-response` | Confirm → contain → preserve evidence → recover → communicate → post-mortem |

Review agents remain read-only. Parallel writers require isolated worktrees and may not modify shared contracts, migrations, lockfiles, or central configuration concurrently.

## Security model

The kit is designed around these constraints:

- least privilege by default;
- read-only review agents;
- one bounded implementation task per writing agent;
- explicit trust boundaries and negative tests;
- non-destructive installation unless the operator authorizes replacement;
- no inference of test, deployment, hardware, or security evidence;
- fresh verification before release claims;
- machine-readable manifests with file hashes;
- no secrets, production credentials, or private source in evaluation fixtures.

Please report vulnerabilities through [GitHub private vulnerability reporting](https://github.com/nailuJ-dev/software-engineering-agent-kit/security/advisories/new), not public issues. See [`SECURITY.md`](SECURITY.md).

## Validation and development

Requirements: Python 3.11 or later. The runtime CLI has no external Python dependency.

Run the complete local verification suite:

```bash
python -m unittest discover -s tests -v
python evals/run_static.py
./secure-kit validate
bash scripts/verify.sh
```

Build a release archive and checksum:

```bash
bash scripts/package.sh dist
```

Static evaluation verifies catalog consistency and deterministic trigger fixtures. Live Codex behavior is only claimed when a separate evidence report records the runtime, version, prompt, output, and result.

## Project status

Version `1.x` is suitable for experimentation and controlled adoption. Agent behavior still depends on the runtime, repository context, available tools, and model capabilities. Treat generated analysis as engineering assistance, not as a substitute for independent security, legal, compliance, or safety review.

See [`ROADMAP.md`](ROADMAP.md) for planned work.

## Contributing

Contributions are welcome. Start with a focused issue for a new agent, skill, bundle, breaking catalog change, or governance proposal.

Before opening a pull request:

```bash
python -m unittest discover -s tests -v
python evals/run_static.py
./secure-kit validate
```

New skills require positive, negative, and pressure fixtures before their `SKILL.md` changes. New agents must remain narrow, avoid model pinning, and use the least-privileged sandbox.

Read [`CONTRIBUTING.md`](CONTRIBUTING.md), [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md), and [`GOVERNANCE.md`](GOVERNANCE.md).

## Maintainer

Created and maintained by **Julian Buzaré**, with contributions from the open-source community.

- Repository: <https://github.com/nailuJ-dev/software-engineering-agent-kit>
- Issues: <https://github.com/nailuJ-dev/software-engineering-agent-kit/issues>
- Discussions: <https://github.com/nailuJ-dev/software-engineering-agent-kit/discussions>

## License

Licensed under the [Apache License 2.0](LICENSE).

Copyright © 2026 Julian Buzaré and contributors.
