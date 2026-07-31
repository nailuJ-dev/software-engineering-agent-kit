# Parallel Review Orchestration

Dispatch `test-engineer`, `security-reviewer`, and `reliability-reviewer` as read-only reviewers on the same integrated diff. Add `embedded-rust-reviewer` for firmware and `compliance-reviewer` for customer, privacy, accessibility, licensing, or lifecycle changes. Each reviewer returns evidence-backed findings, assumptions, missing checks, and severity. The main agent deduplicates by root cause, resolves conflicting claims against source evidence, and does not average severities. Writers are never dispatched in parallel to overlapping files.
