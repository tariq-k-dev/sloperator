---
name: create-test-program
description: Create a minimal SlopLang example program for a language feature and add an exact-output test for it
---

# Create Test Program

Given a SlopLang language feature, create a minimal example program and an exact-output test.

## Workflow

1. **Verify the feature in `docs/spec.md`.**
   Read the relevant section of `docs/spec.md` and confirm the exact syntax, tokens, types, and runtime behavior. Do not rely on memory or guess at syntax; the spec is authoritative.

2. **Write a minimal example in `examples/`.**
   Add a new `.slop` file named after the feature (for example, `examples/strings.slop`). Keep it small and focused on demonstrating the feature. Follow the spec exactly, including emoji tokens (`✨`, `✅`, `❌`), curly quotes (`“ ”`), and em-dash comments (`—`). The program must exit cleanly and print non-empty output.

3. **Add an exact-output test in `tests/test_example_outputs.py`.**
   Add a test that runs the example and asserts its exact stdout. Use `run_source` from `sloperator.runner` and read the example file as UTF-8:

   ```python
   from pathlib import Path

   from sloperator.runner import run_source

   EXAMPLES = Path(__file__).resolve().parent.parent / "examples"


   def test_<feature>_example_output():
       source = (EXAMPLES / "<feature>.slop").read_text(encoding="utf-8")
       result = run_source(source)
       assert result.stderr == ""
       assert result.exit_code == 0
       assert result.stdout == "<exact expected output>\n"
   ```

   Match the existing style of `tests/test_example_outputs.py` if it already exists. The expected output must be exact, including newlines and spacing.

4. **Verify.**
   Run `uv run pytest tests/test_example_outputs.py -q` and confirm the new test passes. Also run `uv run pytest` to ensure the new example passes the existing example checks.
