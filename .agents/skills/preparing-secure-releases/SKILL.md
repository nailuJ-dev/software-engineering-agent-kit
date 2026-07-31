---
name: preparing-secure-releases
description: Use when deciding whether a software version is ready for staging, production, customer delivery, or public distribution.
---

# Preparing Secure Releases

## Overview
Make a release decision from fresh, attributable evidence rather than confidence or partial checks.

## Inputs
- Release commit and artifact
- Acceptance criteria
- Test and security reports
- Migration, rollback, support, and risk records

## Workflow
1. Identify the exact source commit and immutable artifact digest.
2. Run or collect fresh required tests and verify exit codes.
3. Triage vulnerabilities, licenses, secrets, SBOM, signatures, and provenance.
4. Verify migrations in a production-like environment and define rollback or roll-forward.
5. Confirm dashboards, alerts, runbooks, capacity, support, and communications.
6. Return READY, READY WITH ACCEPTED RISKS, or NOT READY with explicit missing evidence.

## Required output
- Decision
- Evidence matrix
- Accepted risks with expiry
- Deployment and rollback checklist

## Stop conditions
- Stop before destructive, irreversible, privileged, or production actions that lack explicit approval.
- Mark every unavailable or unexecuted check; never convert absence of evidence into a pass.

## Common mistakes
- Using tests from another commit
- Accepting risk without an approver
- Rebuilding after approval
