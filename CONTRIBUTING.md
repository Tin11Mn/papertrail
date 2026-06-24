# Contributing to PaperTrail

Thanks for making reproducibility less lonely.

1. Fork, create a focused branch, and install dependencies: `pip install -e ".[dev]"`.
2. Add or update tests with every behavior change.
3. Run `pytest` and `ruff check .`.
4. Keep recommendations evidence-based; never fabricate experimental outcomes.

## Add a template

Add a documented `repro.yaml` under `examples/<framework>/`, including a tiny smoke command,
expected artifact, known constraints, and the source paper/repository.

## Add an advice rule

Extend `src/papertrail/advisor.py`, write a focused test in `tests/`, and state the observable signal
that justifies the recommendation.
