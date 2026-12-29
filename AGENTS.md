# AGENTS.md

Sloperator is a Python 3.13 tree-walking interpreter for SlopLang. Language behavior is defined in [`docs/spec.md`](docs/spec.md); keep implementation and tests aligned with it.

## Layout

- `sloperator.py` — CLI entrypoint.
- `sloperator/lexer/`, `sloperator/parser/`, `sloperator/evaluator/` — pipeline stages; AST nodes in `sloperator/parser/ast.py`.
- `sloperator/runner.py` — runs source through all stages.
- `tests/` — pytest suite.
- `examples/` — example SlopLang programs.
- `playground/` — local web playground.

## Validation

Run from the repo root:

```bash
uv run pytest
uv run ruff format --check
uv run ruff check
uv run ty check
```

To run the comparison tests:

```bash
uv run pytest tests/test_comparisons.py -q
```

## Regression tests

Add a regression test in `tests/` for every bug fix and every new or changed language behavior. New `examples/*.slop` files must exit cleanly with non-empty stdout.

## Formatting

After any code changes, once all logic changes are done, run `uv run ruff format` as a final step.
