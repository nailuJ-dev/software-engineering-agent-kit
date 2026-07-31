---
name: classifying-software-criticality
description: Use when selecting security, reliability, review, and release controls proportionate to software impact.
---

# Classifying Software Criticality

## Overview
Assign a defensible C0-C3 criticality tier and the minimum engineering controls it activates.

## Inputs
- Failure impacts
- Data sensitivity
- Revenue and contractual exposure
- Human, regulatory, and systemic consequences

## Workflow
1. Describe plausible availability, confidentiality, integrity, and safety impacts.
2. Score impact and likelihood on a documented scale.
3. Assign C0 prototype, C1 standard production, C2 business-critical, or C3 regulated/high-assurance.
4. List mandatory controls for design, verification, release, recovery, and independent review.
5. Record who accepts residual risk and when the classification is reviewed.

## Required output
- Criticality decision
- Rationale
- Activated control set
- Review triggers

## Stop conditions
- Stop before destructive, irreversible, privileged, or production actions that lack explicit approval.
- Mark every unavailable or unexecuted check; never convert absence of evidence into a pass.

## Common mistakes
- Classifying by company size
- Using the highest tier without operational capacity
- Allowing a tier with no owner
