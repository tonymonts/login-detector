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

## 3. Catching a missing log file instead of crashing

**Chosen:** catch FileNotFoundError when opening the log, print a clear error,
and return an empty tally.

**Considered:** letting the program crash, or wrapping every function in try.

**Why:**
- A specific error message says exactly what went wrong, instead of a crash.
- try is used only where something outside the code can fail (the file).
  Wrapping everything would hide my own bugs instead of showing them.
- The all clear only prints if a log was actually read (len(tally) > 0).
  Otherwise "No suspicious IPs found" would be a false reassurance.

**Trade off:** more code and more paths to test (file found, file missing,
alerts, no alerts).