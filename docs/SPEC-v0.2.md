# Spec: PaperTrail v0.2

## Objective

Make a reproduction attempt easy to inspect and share: validate expected artifacts, emit both JSON and Markdown reports, and optionally turn collected evidence into LLM recommendations. The default path must remain offline and non-executing unless the user passes `--run`.

## Tech Stack

Python 3.10+, standard-library `urllib` for an optional OpenAI-compatible endpoint, PyYAML for configuration, pytest and ruff for development.

## Commands

```bash
pip install -e ".[dev]"
pytest
ruff check .
repro_vibe "reproduce https://github.com/owner/repo" --config repro.yaml
repro_vibe "reproduce https://github.com/owner/repo" --config repro.yaml --run --report-format both
```

## Project Structure

`src/papertrail/` contains runtime behavior; `tests/` verifies deterministic behavior; `docs/` records product specifications; `.github/workflows/` runs checks on every push and pull request.

## Code Style

Use typed, small functions and stdlib-first dependencies:

```python
def validate_artifacts(repo: Path, expected: list[str]) -> dict[str, bool]:
    return {item: (repo / item).exists() for item in expected}
```

## Testing Strategy

Unit-test parsing, deterministic advice, artifact validation, and Markdown report rendering. Do not test live network calls in CI.

## Boundaries

- Always: preserve logs, distinguish evidence from suggestions, validate configuration.
- Ask first: run third-party commands or use a configured remote LLM endpoint.
- Never: send repository code or secrets to an LLM by default; claim paper reproduction without recorded protocol and metrics.

## Success Criteria

- Expected artifacts appear as pass/fail evidence in generated reports.
- `--report-format markdown` produces a readable report beside JSON.
- LLM mode falls back to deterministic advice on unavailable or malformed responses.
- CI runs tests and linting on supported Python versions.

## Open Questions

Dataset download and GPU scheduling remain intentionally out of scope for v0.2.
