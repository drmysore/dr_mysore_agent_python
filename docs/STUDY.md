# Study

## What Was Borrowed From claw-code

- The separation between CLI, runtime, tools, config, and session persistence.
- The idea that a coding agent should expose explicit tools rather than hide everything inside one opaque prompt.
- The idea that local project context should be assembled systematically.

## What Was Not Borrowed

- Default `danger-full-access`
- plugin execution
- hook execution
- MCP runtime
- background subagents
- shell-first automation

## Why This Narrower Scope Fits drmysore Better

The public `drmysore` repos are mostly:

- GPU benchmarking and inference performance
- quantitative/analytics experiments
- industrial CV and geometry pipelines

That portfolio benefits more from:

- repository understanding
- reproducibility notes
- benchmark/runbook summaries
- safe inspection of configs and scripts

It does not obviously benefit from cloning a full coding-agent operating environment with permissive defaults.

## Conclusion

The right inspiration from `claw-code` is architectural, not literal. `dr_mysore_agent` keeps the architecture and discards the risky execution model.
