# dr_mysore_agent

A safer research and codebase agent inspired by `claw-code`, but narrowed to repository study, reproducibility, and code inspection workflows.

This app deliberately does **not** copy the full `claw-code` surface area. It keeps the useful ideas:

- terminal-first one-shot workflow
- layered local config
- session logging
- explicit tool registry
- provider abstraction

It rejects the risky defaults:

- no shell execution
- no plugin runtime
- no MCP execution path
- no subagents by default
- read-only default permission mode

## Quick start

```bash
cd dr_mysore_agent
python -m pip install -e .
dr-mysore-agent init
dr-mysore-agent doctor
dr-mysore-agent tools
dr-mysore-agent prompt "Summarize this repository and identify risks."
```

## Commands

- `init`: create `.dr_mysore_agent/settings.json`
- `doctor`: show local environment and safety posture
- `tools`: list built-in tools
- `config`: print the active config
- `sessions`: list saved prompt runs
- `prompt`: run a one-shot prompt using the configured provider

## Providers

- `dry-run`: default, no network call, prints the assembled prompt payload
- `openai-compatible`: optional HTTP adapter for chat-completions style APIs via `OPENAI_BASE_URL` and `OPENAI_API_KEY`

## Intended use

`dr_mysore_agent` is aimed at codebase understanding and research workflows:

- inspect a benchmark repo before a run
- summarize a CV or geometry pipeline
- review project structure and entry points
- capture reproducibility notes in session logs

## Status

This is a deliberately conservative v0.1 scaffold, not a full Claude Code replacement.

## Documentation

- [Architecture](docs/ARCHITECTURE.md)
- [Study](docs/STUDY.md)
- [Hardening](docs/HARDENING.md)
- [Testing](docs/TESTING.md)
