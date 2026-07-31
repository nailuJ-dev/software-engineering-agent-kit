# Feature Delivery Orchestration

Use for an approved feature that may change code.

1. `repository-explorer` establishes repository scope and a clean baseline.
2. `product-analyst` produces observable requirements and non-goals.
3. `system-architect` and `threat-modeler` work independently, then the main agent reconciles design and security requirements.
4. A human approves consequential architecture, data, identity, and migration decisions.
5. `implementation-worker` receives one bounded task at a time and uses `implementing-with-tdd`.
6. `test-engineer`, `security-reviewer`, and `reliability-reviewer` review the integrated state in parallel, read-only.
7. `release-manager` evaluates fresh evidence and returns READY, READY WITH ACCEPTED RISKS, or NOT READY.

Do not parallelize writers touching the same contract, schema, migration, lockfile, or central configuration. The final verification must run on the integrated tree.
