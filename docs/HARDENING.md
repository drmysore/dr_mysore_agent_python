# Hardening

## Current posture

- read-only default
- no shell tool
- no plugin execution path
- no MCP execution path
- no background subagents

## Before expanding scope

1. Keep write access opt-in and workspace-bound.
2. Use canonical path checks for any file mutation.
3. Keep networked providers separate from local tools.
4. Require explicit trust before any future plugin or remote-trigger feature.
5. Never default child agents to higher privilege than the parent.
6. Add denial tests before adding new capabilities.

## Features intentionally deferred

- shell execution
- GitHub mutation
- plugin install
- remote triggers
- autonomous task spawning

Those features are useful, but they are exactly where `claw-code` becomes operationally risky.
