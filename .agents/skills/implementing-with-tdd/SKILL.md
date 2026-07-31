---
name: implementing-with-tdd
description: Use when implementing a feature, bug fix, refactor, or behavior change before writing production code.
---

# Implementing with TDD

## Overview
Prove the test can detect the missing behavior before adding the smallest implementation.

## Inputs
- One bounded task
- Acceptance criterion
- Relevant files
- Required verification commands

## Workflow
1. Name one observable behavior and the production change that would make its test fail.
2. Write the smallest focused test using real behavior.
3. Run it and confirm the failure is caused by the missing behavior.
4. Write the minimum production change that passes.
5. Run the focused test, then the relevant regression suite.
6. Refactor only while green and review the diff for scope creep.

## Required output
- Failing-test evidence
- Minimal diff
- Passing focused and regression evidence
- Residual checks

## Stop conditions
- Stop before destructive, irreversible, privileged, or production actions that lack explicit approval.
- Mark every unavailable or unexecuted check; never convert absence of evidence into a pass.

## Common mistakes
- Writing tests after code
- Testing mocks rather than outcomes
- Adding unrelated abstractions
