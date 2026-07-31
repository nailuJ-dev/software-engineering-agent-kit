---
name: reviewing-security-changes
description: Use when reviewing code, configuration, infrastructure, dependencies, or CI changes for security regressions.
---

# Reviewing Security Changes

## Overview
Identify plausible source-to-sink vulnerabilities and insecure defaults with calibrated impact.

## Inputs
- Diff and surrounding code
- Threat model and trust boundaries
- Deployment exposure
- Existing controls

## Workflow
1. Identify changed trust boundaries, privileges, inputs, secrets, dependencies, and network paths.
2. Trace attacker-controlled sources to sensitive sinks.
3. Review authentication, authorization, injection, SSRF, file handling, deserialization, cryptography, logging, and abuse controls.
4. Review CI permissions, lockfiles, images, IaC, artifact integrity, and update channels.
5. Calibrate severity from prerequisites, exposure, impact, and compensating controls.
6. Provide a safe regression test and minimal remediation.

## Required output
- Evidence-backed findings
- Attack path
- Severity rationale
- Remediation and verification

## Stop conditions
- Stop before destructive, irreversible, privileged, or production actions that lack explicit approval.
- Mark every unavailable or unexecuted check; never convert absence of evidence into a pass.

## Common mistakes
- Scanner output without validation
- Severity based only on CVSS
- Unsafe proof-of-concept instructions
