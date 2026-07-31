---
name: responding-to-security-incidents
description: Use when a suspected or confirmed compromise, secret leak, unauthorized access, malicious dependency, or security control failure requires coordinated response.
---

# Responding to Security Incidents

## Overview
Contain impact, preserve evidence, recover safely, communicate appropriately, and prevent recurrence.

## Inputs
- Signal and time window
- Affected assets and identities
- Available logs and responders
- Legal and contractual notification paths

## Workflow
1. Open an incident record, set severity, and assign commander, operations, security, communications, and scribe roles.
2. Preserve evidence and establish a reliable timeline.
3. Contain with the smallest safe action, prioritizing credential revocation before repository cleanup.
4. Determine scope through identity, provider, network, build, artifact, and data logs.
5. Eradicate the cause and recover from a known-good state with heightened monitoring.
6. Evaluate notification duties, publish a blameless post-mortem, and track actions to closure.

## Required output
- Incident timeline
- Containment and recovery record
- Scope assessment
- Communications decisions
- Post-mortem actions

## Stop conditions
- Stop before destructive, irreversible, privileged, or production actions that lack explicit approval.
- Mark every unavailable or unexecuted check; never convert absence of evidence into a pass.

## Common mistakes
- Destroying evidence during cleanup
- Rotating only the visible secret
- Declaring no impact when logs are insufficient
