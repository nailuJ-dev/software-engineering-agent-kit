---
name: writing-architecture-decisions
description: Use when a consequential technical choice needs a durable, reviewable Architecture Decision Record.
---

# Writing Architecture Decisions

## Overview
Preserve decision context, alternatives, consequences, and re-evaluation conditions without creating a design essay.

## Inputs
- Decision context
- Constraints and risks
- Considered options
- Approvers

## Workflow
1. Give the decision a stable identifier and status.
2. State the context and forces without retelling the entire project.
3. Write the decision as a precise commitment.
4. Compare credible alternatives and why they were rejected.
5. Record positive and negative consequences, migration impact, and residual risks.
6. Define validation metrics, owner, and review trigger.

## Required output
- Short ADR with context, decision, alternatives, consequences, and validation

## Stop conditions
- Stop before destructive, irreversible, privileged, or production actions that lack explicit approval.
- Mark every unavailable or unexecuted check; never convert absence of evidence into a pass.

## Common mistakes
- Writing an ADR after the choice with invented alternatives
- Omitting negative consequences
- Leaving the decision ambiguous
