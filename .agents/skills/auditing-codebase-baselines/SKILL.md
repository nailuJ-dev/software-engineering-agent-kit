---
name: auditing-codebase-baselines
description: Use when entering an unfamiliar repository, planning a change, or needing a verified build, test, and architecture baseline.
---

# Auditing Codebase Baselines

## Overview
Establish what the repository actually contains and what currently passes before proposing changes.

## Inputs
- Repository root
- Applicable AGENTS.md files
- Requested scope

## Workflow
1. Inspect repository instructions and version-control status.
2. Map entry points, modules, data stores, integrations, CI, and ownership.
3. Locate authoritative build, test, lint, security, and release commands.
4. Run the smallest safe baseline checks and capture exit codes.
5. Trace the requested behavior through exact files and symbols.
6. Record unknowns, stale documentation, and baseline failures separately.

## Required output
- Repository map
- Execution trace
- Baseline evidence
- Relevant file list
- Unknowns

## Stop conditions
- Stop before destructive, irreversible, privileged, or production actions that lack explicit approval.
- Mark every unavailable or unexecuted check; never convert absence of evidence into a pass.

## Common mistakes
- Editing during exploration
- Treating README claims as executed evidence
- Running destructive setup commands
