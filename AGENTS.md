# AGENTS.md

Sloperator is a tree-walking interpreter for SlopLang (`.slop` files), requiring Python >=3.13 (`.python-version` pins `3.13`) with no runtime dependencies. `docs/spec.md` is the language source of truth; `README.md` covers usage and layout.

## Commands

Run from the project root with `uv`:

```bash
uv run pytest                              # full suite
uv run pytest tests/test_evaluator.py -k arithmetic   # filter tests by keyword
uv run ruff format --check                 # formatting check (line-length 100)
uv run ruff check                          # lint (E, F, I, UP, B)
uv run ty check                            # type checking
uv run sloperator.py [--check] file.slop   # run / syntax-check a program
uv run playground/server.py [port]         # web playground (default port 8080)
```

The `validate` skill (`.agents/skills/validate/SKILL.md`) runs `pytest`, `ruff format --check`, and `ruff check`. The `run_slop` tool (`.opencode/plugins/run-slop.ts`) runs a `.slop` file via `uv run --no-active sloperator.py <filePath>`.

## Architecture

Pipeline: `sloperator/lexer/scanner.py` (`tokenize`, tokens in `sloperator/lexer/tokens.py`) → `sloperator/parser/parser.py` (`parse`, AST in `sloperator/parser/ast.py`) → `sloperator/evaluator/interpreter.py` (`Interpreter`). `sloperator/runner.py` wires the stages (`check_program`, `run_program`, and `run_source(source) -> RunResult` used by end-to-end tests); `sloperator.py` is the CLI entrypoint.

- Errors are `SlopError` subclasses in `sloperator/errors.py` (`LexicalError`, `SlopSyntaxError`, `SlopRuntimeError`), formatted as `SlopLang <kind> error at line N: <message>`. Never let a Python traceback escape; tests assert exact stderr strings.
- `sloperator/runner.py` raises Python's recursion limit to 20,000; `Interpreter` enforces `MAX_CALL_DEPTH = 500` on `clanker` calls (`stack overflow (call depth exceeded 500)`) and catches `RecursionError` as `stack overflow`.
- Values are `int | str | bool | None | SlopFunction | Builtin` (`sloperator/evaluator/values.py`). Because `bool` subclasses `int`, use `is_number()` (in `sloperator/evaluator/interpreter.py`) and `type_name()` / `values_equal()` / `stringify()` (in `sloperator/evaluator/values.py`) rather than `isinstance(x, int)` or `==` — e.g. `✅ == 1` must be `❌`, and unary `-` must reject booleans.
- Division truncates toward zero using integer arithmetic (`abs(left) // abs(right)` with sign, not floor `//` or float `int(a / b)` since numbers are arbitrary-precision integers); `-7 / 2` is `-3`.
- `ship` unwinds via the internal `ShipSignal` exception; `Environment` (`sloperator/evaluator/environment.py`) tracks `mutable` and `loadbearing` flags on `Binding` (`slop` is mutable; `loadbearing` and `clanker`/built-in bindings are immutable with distinct reassignment errors).

## Conventions and gotchas

- SlopLang source in tests and examples uses real Unicode: `“ ”` strings, `—` comments, `✨` terminators, `✅`/`❌` (optional `U+FE0F` variation selector is accepted on emoji tokens). Straight quotes (`"`), `;`, `//`, and en dash (`–`) raise dedicated lexical errors by design.
- `tests/test_examples.py` auto-discovers every `examples/*.slop` and requires exit 0, empty stderr, and non-empty stdout — any new example must satisfy this.
- `tests/test_errors.py` asserts exact error messages; update it when changing diagnostics.
- `playground/server.py` appends run results to `logs/runs.log` (gitignored, watcher-ignored). `uv.lock` is in `.ignore` (hidden from search tools) but still tracked by git.
- `opencode.jsonc` denies `read` on `*.env` (do not try to read `.env`) and denies `subagent` on `explore`; `run_slop` is pre-allowed while `shell` prompts (`ask`).
