# AGENTS.md

Sloperator is a tree-walking interpreter for SlopLang (`.slop` files), written in Python >=3.13 with no runtime dependencies.

## Project layout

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

## Validation

Run from the project root with `uv`:

```bash
uv run pytest              # tests
uv run pytest tests/test_comparisons.py  # comparison tests
uv run ruff format --check # formatting
uv run ruff check          # linting
uv run ty check            # type checking
```

## Formatting

After any code changes, run `uv run ruff format` to format the code.

## Regression tests

Add a regression test whenever you fix a bug or change behavior: reproduce the original problem in `tests/` (end-to-end via `run_source` in `sloperator/runner.py` where practical) and assert the exact expected output or error message. Update `tests/test_errors.py` when changing diagnostics, and make sure any new `examples/*.slop` passes `tests/test_examples.py`.

## Language behavior

See [docs/spec.md](docs/spec.md) for the language source of truth: syntax, grammar, semantics, operators, and error behavior.
