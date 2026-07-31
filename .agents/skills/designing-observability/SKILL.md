---
name: designing-observability
description: Use when defining logs, metrics, traces, SLI/SLOs, alerts, dashboards, audit events, or operational diagnostics.
---

# Designing Observability

## Overview
Make user impact, causality, saturation, and recovery measurable without leaking sensitive data.

## Inputs
- Critical user journeys
- Architecture and dependencies
- Failure modes
- Support and incident model

## Workflow
1. Define SLIs from user-visible success, latency, freshness, and durability.
2. Set achievable SLOs and error-budget windows.
3. Emit structured logs with service, version, environment, correlation, result, and duration.
4. Propagate trace context across remote boundaries and record deployment events.
5. Build golden-signal dashboards and capacity views.
6. Alert on actionable symptoms and budget burn, linking every alert to an owner and runbook.

## Required output
- SLI/SLO table
- Telemetry schema
- Dashboards
- Alert rules
- Privacy exclusions

## Stop conditions
- Stop before destructive, irreversible, privileged, or production actions that lack explicit approval.
- Mark every unavailable or unexecuted check; never convert absence of evidence into a pass.

## Common mistakes
- Logging tokens or payloads by default
- Alerting on every internal metric
- SLOs disconnected from support commitments
