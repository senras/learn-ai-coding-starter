---
name: create-test-program
description: Given a SlopLang language feature, read docs/spec.md, write an example program in examples/, and add an exact-output test for it in tests/test_example_outputs.py
---

# Create Test Program

Given a SlopLang language feature, create a runnable example program that demonstrates it and an exact-output test that pins down what it prints.

## Steps

1. **Read the specification.** Read `docs/spec.md` and find the section(s) covering the requested feature. Note the exact syntax, semantics, and output formatting (for example, `hallucinate` separates arguments with single spaces and ends with a newline; booleans print as `✅`/`❌`; nil prints as `nil`). Do not rely on memory of other languages.

2. **Write the example.** Create `examples/<feature>.slop` (lowercase, underscores if needed, matching the style of existing examples such as `examples/arithmetic.slop` and `examples/hello.slop`):
   - Use only syntax and behavior described in `docs/spec.md`.
   - Keep it small and focused on the feature; a short leading `—` comment explaining what it shows is welcome.
   - Use the real SlopLang tokens: `“ ”` for strings, `✨` to terminate statements, `—` for comments, `✅`/`❌` for booleans.
   - Make sure the program prints non-empty output, because `tests/test_examples.py` requires every example to exit 0 with empty stderr and non-empty stdout.

3. **Run the example** to confirm its actual output:

   ```bash
   uv run sloperator.py examples/<feature>.slop
   ```

   If the output differs from what `docs/spec.md` says it should be, stop and report the discrepancy instead of encoding the wrong behavior in a test.

4. **Add the exact-output test.** Add a test to `tests/test_example_outputs.py` (create the file if it does not exist) that runs the example through `run_source` and asserts the exact stdout, empty stderr, and exit code 0. Follow this pattern:

   ```python
   from pathlib import Path

   from sloperator.runner import run_source

   EXAMPLES_DIR = Path(__file__).resolve().parent.parent / "examples"


   def test_<feature>_example_output():
       source = (EXAMPLES_DIR / "<feature>.slop").read_text(encoding="utf-8")
       result = run_source(source)
       assert result.exit_code == 0
       assert result.stderr == ""
       assert result.stdout == "<exact expected output>\n"
   ```

   Keep the expected string exact, including spaces, blank lines, and the trailing newline. If the file already has helpers or a different structure, match the existing style.

5. **Validate.** Run the relevant checks from the project root:

   ```bash
   uv run pytest tests/test_example_outputs.py tests/test_examples.py
   uv run ruff format --check
   uv run ruff check
   uv run ty check
   ```

   Run `uv run ruff format` if formatting fails. Report which checks passed and which failed.
