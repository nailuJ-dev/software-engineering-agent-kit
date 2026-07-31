---
name: classifying-sensitive-data
description: Use when software collects, derives, stores, logs, transmits, exports, or deletes personal, confidential, regulated, or secret data.
---

# Classifying Sensitive Data

## Overview
Create a data inventory that drives access, retention, encryption, logging, and deletion controls.

## Inputs
- Data fields and derived data
- Actors and purposes
- Storage and transfer locations
- Retention and deletion obligations

## Workflow
1. Inventory data from collection through deletion.
2. Classify each dataset by confidentiality, integrity, availability, and regulatory sensitivity.
3. Record purpose, lawful or contractual basis, owner, source of truth, and recipients.
4. Define minimization, retention, export, correction, and deletion behavior.
5. Map encryption, key management, access, audit, masking, and backup controls.
6. Identify prohibited log and telemetry fields.

## Required output
- Data inventory
- Flow map
- Control matrix
- Retention schedule

## Stop conditions
- Stop before destructive, irreversible, privileged, or production actions that lack explicit approval.
- Mark every unavailable or unexecuted check; never convert absence of evidence into a pass.

## Common mistakes
- Ignoring derived identifiers
- Copying production data into development
- Treating encryption as a substitute for access control
