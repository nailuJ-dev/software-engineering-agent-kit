---
name: designing-api-contracts
description: Use when creating or changing HTTP, RPC, GraphQL, event, webhook, or machine-to-machine interfaces.
---

# Designing API Contracts

## Overview
Create stable, bounded, secure, and observable contracts with explicit compatibility behavior.

## Inputs
- Consumer journeys
- Domain commands and resources
- Identity and authorization model
- Volume and latency constraints

## Workflow
1. Define operations in domain language and choose the interface style from consumer needs.
2. Specify authentication and authorization per operation.
3. Bound sizes, pagination, filters, sorting, timeouts, and quotas.
4. Define idempotency and concurrency behavior for mutations.
5. Standardize errors without leaking internals.
6. Version schemas for backward compatibility and add contract tests.

## Required output
- Machine-readable contract
- Error model
- Compatibility policy
- Contract test plan

## Stop conditions
- Stop before destructive, irreversible, privileged, or production actions that lack explicit approval.
- Mark every unavailable or unexecuted check; never convert absence of evidence into a pass.

## Common mistakes
- Trusting tenant identifiers from clients
- Unbounded list endpoints
- Changing field meaning in place
