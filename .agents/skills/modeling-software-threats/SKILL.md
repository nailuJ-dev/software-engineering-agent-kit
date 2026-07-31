---
name: modeling-software-threats
description: Use when a new system, trust boundary, identity flow, payment flow, sensitive-data flow, or critical integration needs security analysis.
---

# Modeling Software Threats

## Overview
Translate assets and trust boundaries into prioritized attack scenarios, controls, and tests.

## Inputs
- Scope and architecture
- Actors and assets
- Data classifications
- Dependencies and trust boundaries

## Workflow
1. Draw data flows and mark trust boundaries.
2. Apply STRIDE to each component and flow.
3. Write abuse cases from attacker goals, including denial of service and business abuse.
4. Estimate likelihood and impact using documented assumptions.
5. Assign preventive, detective, and recovery controls.
6. Create negative tests and track residual risk with owners.

## Required output
- Threat model
- Abuse cases
- Risk table
- Security requirements
- Negative tests

## Stop conditions
- Stop before destructive, irreversible, privileged, or production actions that lack explicit approval.
- Mark every unavailable or unexecuted check; never convert absence of evidence into a pass.

## Common mistakes
- Listing OWASP categories without system context
- Only preventive controls
- Risk with no verification method
