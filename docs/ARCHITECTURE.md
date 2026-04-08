# Architecture

## Goal

`dr_mysore_agent` is a deliberately narrow agent shell for research and codebase workflows. It borrows the useful structural ideas from `claw-code`:

- clear CLI entry point
- runtime/session abstraction
- tool registry
- provider abstraction
- local config

It rejects the broad execution model:

- no shell tool
- no plugin runtime
- no MCP execution
- no implicit subagents
- no full-access default

## Components

- `src/dr_mysore_agent/cli.py`
  The user-facing command surface.
- `src/dr_mysore_agent/config.py`
  Local `.dr_mysore_agent/settings.json` management.
- `src/dr_mysore_agent/runtime.py`
  One-shot prompt orchestration.
- `src/dr_mysore_agent/study.py`
  Safe workspace study builder that samples likely text files.
- `src/dr_mysore_agent/tools.py`
  Read-only inspection tools.
- `src/dr_mysore_agent/provider.py`
  Dry-run and OpenAI-compatible provider adapters.
- `src/dr_mysore_agent/session.py`
  Session persistence under `.dr_mysore_agent/sessions/`.
- `src/dr_mysore_agent/permissions.py`
  Minimal permission layer with conservative defaults.

## Request Flow

1. CLI resolves the workspace root.
2. Config is loaded or initialized.
3. A local workspace study is built from project files.
4. A provider request is assembled.
5. The response is stored as a session artifact.

## Design Differences From claw-code

- `claw-code` aims to be an agent runtime platform.
- `dr_mysore_agent` aims to be a safe repo/research assistant.
- `claw-code` supports broad tool execution and multi-agent orchestration.
- `dr_mysore_agent` starts with read-only inspection and optional text-only provider calls.
- `claw-code` defaults to high privilege.
- `dr_mysore_agent` defaults to `read-only`.
