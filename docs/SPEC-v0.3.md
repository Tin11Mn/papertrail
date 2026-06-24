# Spec: Researcher-first reproduction workflow

## Objective

Let a graduate student turn a paper repository into a safe, minimal experiment without guessing an entry point or confusing a planned Docker environment with an executed one.

## Commands

```bash
repro_vibe "reproduce https://github.com/owner/repo" --config repro.yaml
repro_vibe "reproduce https://github.com/owner/repo" --config repro.yaml --run
pytest
ruff check .
```

## Project Structure

`repository.py` discovers likely smoke commands; `runner.py` executes both install and run phases; `config.py` preserves paper protocol metadata; `docs/RESEARCHER-AUDIT.md` records the user-journey audit.

## Code Style

Use small typed functions and preserve failures as data rather than raising away the report.

## Testing Strategy

Test command discovery, configuration validation, artifact timing, command failure capture, and Docker command construction without invoking Docker or a network.

## Boundaries

- Always: report a command failure, preserve paper metadata, and validate artifacts after execution.
- Ask first: execute repository code or contact an LLM endpoint.
- Never: silently choose a full training command, run host commands when `runtime: docker`, or assert paper equivalence from artifact existence.

## Success Criteria

- A planning report suggests a smoke command only when a plausible entry point exists.
- Local runs execute configured install commands before configured run commands.
- Docker runs build and execute in the generated image rather than on the host.
- Timeout and command failures still result in a report.
