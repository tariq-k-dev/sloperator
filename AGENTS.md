# AGENTS.md

Sloperator is a Python 3.13 tree-walking interpreter for SlopLang. `docs/spec.md` is the language source of truth; keep implementation and tests aligned with it.

## Commands

Run from the repo root with `uv` (no runtime dependencies; dev deps are pytest, ruff, ty):

```bash
uv run sloperator.py examples/fizzbuzz.slop   # run a program
uv run sloperator.py --check file.slop        # parse only, no execution
uv run pytest                                 # full suite
uv run pytest tests/test_lexer.py::test_keywords_operators_and_emoji  # single test
uv run ruff format --check
uv run ruff check
uv run ty check
uv run playground/server.py                   # playground at http://localhost:8080
```

The `validate` skill runs pytest, ruff format check, and ruff check (it omits `ty check`; run that too when changing Python code). Ruff config: line length 100, rules `E,F,I,UP,B`.

## Architecture

- `sloperator.py` — CLI entrypoint; exit codes: 0 success, 1 SlopLang error, 2 usage/read error.
- `sloperator/runner.py` — pipeline `tokenize -> parse -> Interpreter`; `check_program`, `run_program`, `run_source` return `SlopError | None` / `RunResult` instead of raising. Raises the Python recursion limit to 20,000; SlopLang call depth is separately capped at 500.
- `sloperator/lexer/`, `parser/`, `evaluator/` — stages; AST nodes live in `parser/ast.py`.
- `playground/server.py` — subprocesses `sloperator.py` with a 5s timeout and appends JSON results to `logs/runs.log` (gitignored).
- `tests/test_examples.py` — every `examples/*.slop` must exit cleanly with non-empty stdout; new examples must satisfy this.

## Gotchas

- SlopLang source uses Unicode tokens: `“ ”` strings, `—` comments, `✨` statement terminator, `✅`/`❌` booleans. Straight quotes, `;`, `//`, and en dash are lexical errors with hints. Tests and examples must use the real characters.
- Errors must never leak Python tracebacks; diagnostics go to stderr as `SlopLang <kind> error at line N: ...`, and stdout produced before a runtime error is preserved.
- `.env` is intentionally unreadable via OpenCode permissions; do not try to read it. `.ignore` excludes `uv.lock` from ripgrep searches.
- OpenCode setup: `opencode.jsonc` defines permissions; `.opencode/plugins/run-slop.ts` provides the `run_slop` tool (runs `uv run --no-active sloperator.py <path>`); `.opencode/agents/review.md` is a read-only review agent.
