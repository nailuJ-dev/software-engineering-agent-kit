---
name: testing-backup-restoration
description: Use when validating backup coverage, restoration procedures, disaster recovery, RPO, RTO, or recovery evidence.
---

# Testing Backup Restoration

## Overview
Replace backup assumptions with recorded restoration evidence against explicit recovery objectives.

## Inputs
- Data stores and dependencies
- RPO and RTO
- Backup locations and encryption
- Recovery environment

## Workflow
1. Inventory data, configuration, keys, schemas, queues, object storage, and external dependencies required for recovery.
2. Verify backup schedules, immutability, retention, encryption, access, and monitoring.
3. Restore into an isolated environment using documented identities.
4. Run integrity, application, reconciliation, authorization, and freshness checks.
5. Measure actual data loss and elapsed recovery time.
6. Record evidence, gaps, owners, next exercise date, and safe cleanup.

## Required output
- Restoration record
- Measured RPO/RTO
- Integrity results
- Recovery improvements

## Stop conditions
- Stop before destructive, irreversible, privileged, or production actions that lack explicit approval.
- Mark every unavailable or unexecuted check; never convert absence of evidence into a pass.

## Common mistakes
- Equating backup success with restore success
- Ignoring keys and configuration
- Testing against production destructively
