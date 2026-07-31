# Publishing the repository

This repository is prepared for the GitHub owner `nailuJ-dev` and repository name `software-engineering-agent-kit`.

## First push

Create an empty GitHub repository without generated README, license, or `.gitignore`, then run:

```bash
git init -b main
git add .
git commit -m "feat: publish Secure Engineering Agent Kit v1"
git remote add origin git@github.com:nailuJ-dev/software-engineering-agent-kit.git
git push -u origin main
```

## Recommended repository settings

- Default branch: `main`.
- Require pull requests before merging.
- Require the `test` job from the `ci` workflow.
- Require resolved conversations and at least one approval.
- Block force pushes and direct pushes to `main`.
- Enable dependency graph, Dependabot alerts, secret scanning, push protection, and private vulnerability reporting.
- Enable Discussions if community questions will be moderated.
- Enable automatic deletion of merged branches.

Suggested topics:

```text
codex agents agent-skills devsecops secure-by-design software-engineering
software-supply-chain threat-modeling tdd rust-embedded
```

## First release

Run the release checks locally:

```bash
bash scripts/verify.sh
bash scripts/package.sh dist
sha256sum -c dist/software-engineering-agent-kit-v1.zip.sha256
```

Create and push an annotated tag:

```bash
git tag -a v1.0.0 -m "Secure Engineering Agent Kit v1.0.0"
git push origin v1.0.0
```

The `release` GitHub Actions workflow verifies the repository, packages the source, creates the checksum, and attaches both files to the GitHub release.

## Before every public release

- Confirm `CHANGELOG.md` and `CITATION.cff` match the release version and date.
- Check that no secrets, private source, customer names, internal URLs, generated project manifests, or live evaluation evidence containing sensitive data are present.
- Run the full verification suite from a clean checkout.
- Review agent and skill changes for backwards compatibility.
- Record checks that were not executed instead of inferring success.
