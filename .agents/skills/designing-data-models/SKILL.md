---
name: designing-data-models
description: Use when defining entities, invariants, storage technology, indexes, migrations, retention, or multi-tenant data boundaries.
---

# Designing Data Models

## Overview
Model domain ownership and invariants before choosing storage structures.

## Inputs
- Entities and lifecycle
- Access patterns
- Atomic invariants
- Volume, retention, and tenant boundaries

## Workflow
1. Define stable identities, ownership, states, transitions, and derived fields.
2. Identify invariants requiring atomic enforcement.
3. Choose the simplest storage model supporting transactions and queries.
4. Design indexes from measured access patterns and realistic cardinality.
5. Plan expand-and-contract migrations with coexistence and rollback.
6. Define retention, export, deletion, backup, and reconciliation.

## Required output
- Domain model
- Schema
- Invariant table
- Index rationale
- Migration plan

## Stop conditions
- Stop before destructive, irreversible, privileged, or production actions that lack explicit approval.
- Mark every unavailable or unexecuted check; never convert absence of evidence into a pass.

## Common mistakes
- Designing tables from screens
- Adding databases for hypothetical scale
- Destructive one-step migrations
