# Orchestration

Use the playbooks in `orchestration/`. Reviewers are read-only. Only bounded implementation workers write. Parallel writers must use isolated worktrees and may not share contracts, migrations, lockfiles, or central configuration. Final verification always runs on the integrated tree.
