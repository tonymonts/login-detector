# Decisions

## 1. Branches and pull requests instead of committing to main

**Chosen:** a new branch for each change, merged into main through a pull request.

**Considered:** committing straight to main.

**Why:**
- Quality control: changes are checked before they reach main.
- Mistakes can be fixed on a new branch without touching main directly
  (used when the first P1 commit had errors, fixed through fix-p1).

**Trade off:** more steps for every change (branch, commit, push, PR, merge, pull)
compared with pushing straight to main.

## 2. Splitting the detector into functions

**Chosen:** two functions: one counts failed logins per IP, one prints alerts.

**Considered:** one script running top to bottom.

**Why:**
- Reusable: the same code reads any log by changing one input.
- Easier to fix: a bug in counting means looking at one function, not the whole script.

**Trade off:** more code and more setup to write than a single script.