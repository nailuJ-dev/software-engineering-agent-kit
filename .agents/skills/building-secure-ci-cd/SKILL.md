---
name: building-secure-ci-cd
description: Use when creating or revising continuous integration, delivery, deployment, policy gates, or release automation.
---

# Building Secure CI/CD

## Overview
Create fast feedback and progressive promotion while minimizing CI privilege and supply-chain exposure.

## Inputs
- Repository and stack
- Risk tier
- Test and security commands
- Environments and deployment strategy

## Workflow
1. Put deterministic fast checks first: format, lint, types, unit tests, and secrets.
2. Add SAST, SCA, licenses, build, integration, contracts, IaC, and image scanning according to risk.
3. Use minimal job permissions, isolated ephemeral runners, immutable action references where policy requires, and no secrets for untrusted forks.
4. Generate SBOM, signatures, and provenance for the built artifact.
5. Promote the same artifact through protected environments.
6. Use smoke checks, progressive rollout, post-deploy verification, and documented rollback.

## Required output
- Pipeline graph
- Gate policy
- Permission model
- Promotion and rollback process

## Stop conditions
- Stop before destructive, irreversible, privileged, or production actions that lack explicit approval.
- Mark every unavailable or unexecuted check; never convert absence of evidence into a pass.

## Common mistakes
- A single long serial job
- Deployment from a mutable branch
- Security checks that cannot block or expire exceptions
