---
name: create-and-validate
description: Given a SlopLang language feature, create an example program and exact-output test, then run the full validation suite
---

# Create and Validate

Given a SlopLang language feature, create a runnable example program with an exact-output test, then validate the project.

## Steps

1. **Create the test program.** Load and follow the `create-test-program` skill to write the example and its exact-output test.

2. **Validate.** Load and follow the `validate` skill to run the full validation suite.

3. **Report.** Summarize which checks passed and which failed, reporting failures before proposing fixes.
