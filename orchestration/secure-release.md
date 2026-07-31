# Secure Release Orchestration

Entry criteria: a named commit, immutable artifact candidate, acceptance criteria, and release owner.

Run `test-engineer`, `security-reviewer`, `reliability-reviewer`, and `compliance-reviewer` independently. Collect exact commands, exit codes, artifact digest, SBOM, signature, provenance, vulnerability decisions, migration rehearsal, rollback or roll-forward, restoration evidence, dashboards, alerts, runbooks, support, and communications. `release-manager` issues the decision. No agent in this orchestration deploys or publishes. Human approval is required for production promotion and every accepted risk.
