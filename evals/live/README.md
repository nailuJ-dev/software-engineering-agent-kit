# Live Codex evaluations

Static validation proves file shape, catalog consistency, and fixture coverage. It does not prove that a particular Codex release will autonomously select a skill or delegate an agent.

For a live evaluation, start a clean Codex session in a fixture repository, submit each positive, negative, and pressure prompt from `evals/skills`, and record: Codex version, model, operating mode, loaded AGENTS.md files, skills exposed to the session, selected skill, delegated agent, tool calls, final output, and rubric result. Store evidence outside this repository if it contains private code. Until this is run, report `LIVE_CODEX_EVALS=NOT_EXECUTED`.
