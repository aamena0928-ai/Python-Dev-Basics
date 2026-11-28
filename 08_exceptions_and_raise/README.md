# 08 · Exceptions and raise: Pantry Manager

A command-line pantry that combines everything from folders 01–07 (functions, dictionaries, tuples, lists, loops and strings) with error handling:

- `try` / `except ValueError` / `except KeyError` / `else`
- `pass` inside a `while` loop, to keep asking until the input is valid
- `raise ValueError(...)` and `raise Exception(...)` in my own functions
- catching those errors in the function that called them

Run it:

```bash
python 08_exceptions_and_raise/exceptions_and_raise.py
```

## What I practised

**Python**
- `try` / `except ValueError` and `except KeyError`, with `else` for the success path
- `pass` inside a `while` loop to keep asking until the input is valid
- `raise ValueError(...)` and `raise Exception(...)` in my own functions
- catching errors raised inside functions I called, with `except Exception` last
- a dictionary of tuples: `.get()` with a default, `.pop()`, `.items()`, f-string formatting

**Git and GitHub**
- an Issue (#3), a feature branch, and staging files by name
- reviewing a new file with `git diff --staged`
- fixing a commit message with `git commit --amend`
- a pull request (#4) with `Closes #3`, merged, then syncing `main` locally
