# Contributing

Contributions are welcome through focused pull requests. Open an issue for new agents, skills, breaking catalog changes, or governance proposals.

Run before submitting:

```bash
python -m unittest discover -s tests -v
python evals/run_static.py
./secure-kit validate
```

New skills require positive, negative, and pressure fixtures before the SKILL.md change. Keep discovery descriptions limited to triggering conditions. New agents must remain narrow, avoid model pinning, and use the least-privileged sandbox. Update CHANGELOG.md for user-visible changes and sign commits if your organization requires it.
