---
name: reviewing-code-changes
description: Use when reviewing a pull request, patch, commit, or local diff for correctness, maintainability, compatibility, and operability.
---

# Reviewing Code Changes

## Overview
Find material defects by tracing changed behavior, not by commenting on style already enforced by tools.

## Inputs
- Diff and base revision
- Task or acceptance criteria
- Repository conventions
- Test evidence

## Workflow
1. Confirm the change matches the stated problem and scope.
2. Trace success and failure paths through changed contracts and invariants.
3. Check error handling, concurrency, migrations, compatibility, and side effects.
4. Verify tests can fail for the defect they claim to cover.
5. Check observability, documentation, rollback, and dependency justification.
6. Report only actionable findings with evidence and severity.

## Required output
- Findings ordered by severity
- Questions and assumptions
- Test gaps
- Verdict

## Stop conditions
- Stop before destructive, irreversible, privileged, or production actions that lack explicit approval.
- Mark every unavailable or unexecuted check; never convert absence of evidence into a pass.

## Common mistakes
- Restating the diff
- Style-only noise
- Claiming a bug without a failing scenario
