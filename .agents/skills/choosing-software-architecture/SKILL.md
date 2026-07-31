---
name: choosing-software-architecture
description: Use when a new system or major change requires comparing architecture styles, deployment boundaries, or build-versus-buy choices.
---

# Choosing Software Architecture

## Overview
Select the least complex architecture that meets measured product and operational constraints.

## Inputs
- Requirements and non-goals
- Traffic and storage estimates
- Team topology
- Security, availability, cost, and compliance constraints

## Workflow
1. Quantify the constraints that can force architectural complexity.
2. Create a simple reference option first.
3. Compare two or three options across delivery speed, coupling, data consistency, failure modes, security, operations, and cost.
4. Prefer a modular monolith and managed services unless independent scaling, isolation, or team autonomy is proven.
5. Define evolution triggers and a reversal or migration path.
6. Record the decision in an ADR.

## Required output
- Options matrix
- Recommendation
- Architecture sketch
- Evolution triggers
- ADR

## Stop conditions
- Stop before destructive, irreversible, privileged, or production actions that lack explicit approval.
- Mark every unavailable or unexecuted check; never convert absence of evidence into a pass.

## Common mistakes
- Choosing by trend
- Using microservices to fix unclear module boundaries
- Ignoring operational ownership
