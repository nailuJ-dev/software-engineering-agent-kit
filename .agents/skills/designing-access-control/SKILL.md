---
name: designing-access-control
description: Use when defining who may perform actions on resources across users, tenants, roles, relationships, services, or administration paths.
---

# Designing Access Control

## Overview
Define server-enforced authorization policies and tests that resist horizontal, vertical, contextual, and indirect bypass.

## Inputs
- Subjects and identities
- Resources and actions
- Tenant and relationship model
- Context and lifecycle transitions

## Workflow
1. Write who can do what to which resource under which context.
2. Choose RBAC, ABAC, ReBAC, or a combination based on policy variability.
3. Derive tenant and subject context from trusted identity, not request authority.
4. Centralize policy decisions while keeping enforcement at every entry path.
5. Design deny-by-default behavior and auditable reasons.
6. Test horizontal, vertical, contextual, bulk, search, export, cache, and background-job paths.

## Required output
- Authorization matrix
- Policy model
- Enforcement points
- Negative test suite

## Stop conditions
- Stop before destructive, irreversible, privileged, or production actions that lack explicit approval.
- Mark every unavailable or unexecuted check; never convert absence of evidence into a pass.

## Common mistakes
- UI-only authorization
- Role supplied by the client
- Forgetting indirect access paths
