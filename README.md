# Sloperator

A tree-walking interpreter for [SlopLang](docs/spec.md), written in Python, built
while working through [Boot.dev's Learn AI Coding](https://www.boot.dev/courses/learn-ai-coding)
course. The language itself is specified in [`docs/spec.md`](docs/spec.md).

## Commands

```bash
uv run sloperator.py examples/fizzbuzz.slop # run a program
uv run pytest                               # run the test suite
uv run ruff format --check                  # formatting check
uv run ruff check                           # lint
uv run ty check                             # type checking
```

## Layout

| Path                    | What it is                                             |
| ----------------------- | ------------------------------------------------------ |
| `sloperator.py`         | Command-line entrypoint                                |
| `sloperator/lexer/`     | Source text to tokens                                  |
| `sloperator/parser/`    | Tokens to AST (`ast.py` holds the node definitions)    |
| `sloperator/evaluator/` | Walks the AST: values, environments, the interpreter   |
| `sloperator/runner.py`  | Runs source through all three stages                   |
| `docs/spec.md`          | The language specification                             |
| `examples/`             | Example programs                                       |
| `tests/`                | Pytest suite                                           |
| `playground/`           | A tiny web server and editor page for running programs |

## Playground

```bash
uv run playground/server.py
```

Then open <http://localhost:8080>.
