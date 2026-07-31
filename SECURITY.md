# Security Policy

## Supported versions

The latest minor release in the `1.x` series is supported. Additional maintenance branches are supported only when explicitly listed in a GitHub security advisory or release note.

## Reporting a vulnerability

Do not report suspected vulnerabilities through public issues, discussions, pull requests, or evaluation fixtures.

Use [GitHub private vulnerability reporting](https://github.com/nailuJ-dev/software-engineering-agent-kit/security/advisories/new).

A useful report includes:

- affected version, agent, skill, bundle, installer path, or manifest field;
- impact and realistic preconditions;
- a minimal and safe reproduction;
- whether secrets, arbitrary file writes, privilege escalation, or unsafe agent behavior are involved;
- suggested mitigations when known.

Never include real credentials, customer data, proprietary source code, or unrelated personal data.

## Response process

Maintainers will acknowledge the report, validate scope and severity, coordinate remediation, and publish an advisory when appropriate. Timelines depend on impact, reproducibility, and maintainer availability; this community project does not guarantee a fixed response SLA.

## Scope notes

Reports about OpenAI services, Codex runtime behavior, or third-party dependencies should also be directed to the relevant vendor. This repository can address its own agent definitions, skills, installer, validator, catalogs, workflows, documentation, and evaluation fixtures.
