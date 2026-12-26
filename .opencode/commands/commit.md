---
description: Review the diff, stage and commit changes, then rebase on origin/main
---

Review the current diff, stage and commit the project changes with `$ARGUMENTS` as the commit message, then run `git pull --rebase origin main`.

Steps:

1. Run `git status` and `git diff` to review the project changes.
2. Stage the changes with `git add -A`.
3. Commit with `git commit -m "$ARGUMENTS"`.
4. Run `git pull --rebase origin main`.
