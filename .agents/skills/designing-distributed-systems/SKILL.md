---
name: designing-distributed-systems
description: Use when a design includes remote calls, queues, streams, replication, partitions, multi-region behavior, or independently deployed services.
---

# Designing Distributed Systems

## Overview
Make partial failure, delivery guarantees, consistency, and recovery explicit at every network boundary.

## Inputs
- Service and data boundaries
- Latency and availability targets
- Ordering and consistency needs
- Peak load and dependency limits

## Workflow
1. List every synchronous and asynchronous boundary.
2. Define timeout, retry budget, jitter, idempotency, concurrency limits, and user-visible failure for each remote call.
3. Define event identity, schema evolution, ordering scope, deduplication, replay, retention, and dead-letter handling.
4. Select consistency guarantees per operation and expose intermediate states.
5. Analyze partitions, hot keys, retry storms, backpressure, and dependency saturation.
6. Design reconciliation, degraded modes, observability, and recovery exercises.

## Required output
- Boundary table
- Failure-mode analysis
- Delivery and consistency contract
- Capacity assumptions

## Stop conditions
- Stop before destructive, irreversible, privileged, or production actions that lack explicit approval.
- Mark every unavailable or unexecuted check; never convert absence of evidence into a pass.

## Common mistakes
- Claiming exactly-once as a broker setting
- Retries without a total budget
- Synchronous call cascades
