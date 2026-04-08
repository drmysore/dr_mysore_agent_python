# Testing

## Strategy

- Test the CLI as the primary contract.
- Prove safe defaults first.
- Keep config, permissions, workspace access, and provider behavior separable.
- Maintain one small end-to-end smoke path.

## Current tests

- `tests/test_config.py`
  Config save/load.
- `tests/test_tools.py`
  Candidate-file discovery plus glob/grep behavior.
- `tests/test_runtime.py`
  Dry-run prompt path.
- `tests/test_cli.py`
  CLI doctor and init flow.

## Local commands

```bash
cd dr_mysore_agent
python -m pip install -e .
python -m unittest discover -s tests -v
python -m dr_mysore_agent doctor
```

## Future tests

- explicit denial tests for any future write tool
- provider response-shape tests for OpenAI-compatible mode
- session export/resume behavior
- canonical path escape tests if write support is added
