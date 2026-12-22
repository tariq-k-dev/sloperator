# Parser Guidelines

## Conventions

- Use one method per grammar rule.
- Make syntax errors describe what token was found.

The grammar in `docs/spec.md` is the source of truth. Keep rule names and
precedence in `parser.py` aligned with it, and use `snake_case` method names
derived from the grammar rules (for example `function_decl`, `var_decl`,
`logic_or`, and `primary`).

## Structure

- `parse(tokens)` is the public entry point (re-exported by `__init__.py`).
  It returns a `Program` (`list[Stmt]`) or raises the first `SlopSyntaxError`.
- Parsing is recursive descent with `self.tokens` and `self.current`. The lexer
  always supplies a trailing `EOF` token, so parsers can rely on it as a
  sentinel.
- Consume input through the cursor helpers: `match`, `check`, `advance`,
  `peek`, `peek_next`, `previous`, `at_end`, and `expect`. `peek_next` is for
  lookahead such as `IDENTIFIER` followed by `=`; avoid arbitrary index access.
- Track context with explicit state such as `function_depth` for `ship`.
  Contextual restrictions that are syntax errors (top-level `clanker`, `ship`
  outside a `clanker`, duplicate parameter names) are reported as
  `SlopSyntaxError` from the parser, with the relevant token's line.

## AST

- AST nodes live in `ast.py` as frozen dataclasses subclassing `Expr` or
  `Stmt`. `Program` is `list[Stmt]`.
- Store `Token` objects on AST nodes when the evaluator needs source location
  or operator information (for example `Literal.token`, `Binary.operator`,
  `Call.paren`, and `FunctionDecl.name`). Child collections are tuples.
- Expose `line` on expression nodes by delegating to the relevant `Token`.

## Errors

- Report errors via `self.error(token, message)` so diagnostics include
  `, found '<lexeme>'` for real tokens and `, but reached end of file` for
  `EOF`. Messages should state what was expected and the context, for example
  `expected '}' to close block` rather than a bare `expected '}'`.
- Messages use the language's real Unicode characters (`✨`, smart quotes),
  never ASCII substitutes such as `;` or straight quotes.
- Parser errors must never leak Python tracebacks and must report the line of
  the offending `token`.

## Tests

- Add or update tests in `tests/test_parser.py` for new grammar rules and AST
  shapes, plus exact syntax-error messages and line numbers.
- Update `docs/spec.md` first when changing the grammar; implementation and
  tests must stay aligned with it.
