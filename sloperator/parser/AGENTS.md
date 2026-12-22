# Parser conventions

- Use one method per grammar rule. Each rule in `docs/spec.md` gets its own `Parser` method (e.g. `logic_or`, `comparison`, `primary`); don't fold multiple rules into one method.
- Make syntax errors describe what token was found. Raise `SlopSyntaxError` through `self.error(token, message)` so the message reports the offending token (`found '<lexeme>'`, or `reached end of file` at EOF) rather than only what was expected.
