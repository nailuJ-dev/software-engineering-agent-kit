---
name: securing-software-supply-chains
description: Use when adding dependencies, changing builds, publishing artifacts, configuring CI runners, or preparing SBOM, signing, provenance, and update processes.
---

# Securing Software Supply Chains

## Overview
Make source, dependencies, build identity, artifacts, and updates traceable and tamper-evident.

## Inputs
- Repositories and build systems
- Dependencies and lockfiles
- CI identities and permissions
- Artifact registries and update channels

## Workflow
1. Protect source branches, reviews, and sensitive ownership paths.
2. Lock dependencies and evaluate maintenance, transitive surface, licenses, and replacement plans.
3. Isolate untrusted pull requests from secrets and privileged runners.
4. Build once in a controlled environment and promote immutable artifacts.
5. Generate SBOM, sign artifacts, attach provenance, and verify before deployment.
6. Define vulnerability monitoring, VEX decisions, revocation, and compromised-release withdrawal.

## Required output
- Supply-chain control map
- Dependency policy
- Artifact verification procedure
- Withdrawal runbook

## Stop conditions
- Stop before destructive, irreversible, privileged, or production actions that lack explicit approval.
- Mark every unavailable or unexecuted check; never convert absence of evidence into a pass.

## Common mistakes
- Rebuilding per environment
- Secrets available to forked PR jobs
- SBOM with no artifact identity
