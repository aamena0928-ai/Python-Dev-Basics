# 10 · Unit Tests: Sales Data Cleaning

A teammate wrote small functions that clean raw sales data (names, prices, totals and discounts) before it goes into a report. My job is to write **unit tests** with **pytest** that prove the functions work, and to find and fix the bug the tests uncover.

This is how data teams work: code that cleans data feeds reports and dashboards, so it is tested before it's trusted.

## Folder layout

```
10_unit_tests/
├── sales_cleaning.py          ← the code under test (with type hints)
├── requirements.txt           ← pytest and ruff (pinned versions)
└── tests/                     ← tests live in their own folder
    ├── __init__.py            ← makes tests/ a package
    └── test_sales_cleaning.py ← my tests (8 tests)
```

Tests are kept **separate** from the code, in a `tests/` folder with **one test file per module** (`sales_cleaning.py` → `test_sales_cleaning.py`). Each test is a small function that checks **one behaviour**, with no tests inside tests. (CS50 calls the folder `test/`; `tests/` is the more common name in company codebases. pytest finds either.)

### How the tests folder was made

The `tests/` folder is already here, but this is how you make one for your next project (run from inside the project folder):
```bash
mkdir tests                          # make the folder
code tests/__init__.py               # an empty file: it makes tests/ a package
code tests/test_sales_cleaning.py    # the test file (the name must start with test_)
```

### What is a package?

- A **module** is one `.py` file, e.g. `sales_cleaning.py`.
- A **package** is a folder of modules with an `__init__.py` file in it, e.g. `tests/`.

`__init__.py` is often empty. Its job is to tell Python (and pytest) "this folder is a package". Because `tests/` is a package, pytest adds the folder *above* it (`10_unit_tests/`) to Python's search path. That's why `from sales_cleaning import ...` works inside the test file even though the code is in a different folder.

## Setup

From inside this folder:
```bash
cd 10_unit_tests
uv venv                              # create .venv
uv pip install -r requirements.txt   # install pytest and ruff into it
```

## Warm-up: assert and AssertionError

`assert` checks that something is True. If it isn't, Python raises an `AssertionError`:
```bash
uv run python -c "assert 1 + 1 == 2"      # nothing happens: it's True
uv run python -c "assert 1 + 1 == 3"      # AssertionError
```
pytest runs your test functions, catches every `AssertionError` and reports it as a **failed test**, instead of the program stopping at the first one.

## Run the tests

```bash
uv run pytest tests                              # every test in the tests/ folder
uv run pytest tests/test_sales_cleaning.py       # one test file
uv run pytest tests -v                           # verbose: one line per test, PASSED or FAILED
uv run pytest tests -q                           # quiet: only dots and the summary
uv run pytest                                    # no folder: searches this folder and all subfolders
uv run pytest --version                          # check which pytest is installed
```

pytest only finds files named `test_*.py` (or `*_test.py`), and inside them, functions whose names **start with `test_`**.

Run the same lint checks that CI runs before you push:
```bash
uv run ruff check .            # finds bugs and bad style (e.g. unused imports)
uv run ruff format --check .   # checks the formatting (uv run ruff format . fixes it)
```

Reading the output:
```
.......F                    each . is a passed test, F is a failed one
E       assert 79.0 == 80   E lines show what went wrong
1 failed, 6 passed          the summary
```

## From the pytest docs

Based on the official [pytest Getting Started guide](https://docs.pytest.org/en/stable/getting-started.html):

| Topic in the guide | Where |
|---|---|
| Install pytest into a virtual environment | Setup (above) |
| Your first test, with plain `assert` | `test_clean_name` |
| Run multiple tests | Run the tests (above) |
| `pytest.raises` to check an error is raised | `test_clean_name_not_text`, `test_parse_price_invalid`, `test_apply_discount_invalid_percent` |
| `pytest.approx` to compare floats | `test_float_prices` |
| `tmp_path`, a temporary folder for tests | Later: a CSV file exercise |
| Grouping tests in a `class Test...` | Later |
| `pytest --fixtures` | Later, with fixtures |

## Git workflow for this exercise (corporate style)

This is the process a data team uses for every change. Practise it step by step.

1. **Issue first.** On GitHub, open an Issue such as "Add unit tests exercise", with what and why, acceptance criteria (e.g. "tests cover normal, bad and edge-case input; pytest and ruff pass in CI") and the `enhancement` label. Note its number (`#n`).
2. **Branch from an up-to-date main**, named `type/short-description`:
   ```bash
   git switch main
   git pull
   git switch -c feat/unit-tests-exercise
   ```
3. **Small Conventional Commits, one logical change each.** Write each message yourself (`feat:`, `test:`, `fix:`, `ci:`, `docs:`, `chore:`), then compare it with Claude's suggestion. Planned commits:
   - the starter exercise (code, README, requirements, empty tests)
   - the CI workflow (`.github/workflows/ci.yml`)
   - the PR template (`.github/pull_request_template.md`)
   - small `test:` commits for the new tests
   - a `fix:` commit for the bug the tests found in `sales_cleaning.py`
   - a `docs:` commit to tidy comments before review

   Before each commit, review your changes and stage files by name:
   ```bash
   git diff
   git add <file>
   git diff --staged
   ```
4. **Push and open a Pull Request.** Run `git push -u origin feat/unit-tests-exercise`. The PR description fills in from the template (Summary, Changes, How I tested it, `Closes #n`).
5. **CI (Continuous Integration).** GitHub Actions runs `.github/workflows/ci.yml` on the PR: `ruff check`, `ruff format --check` and `pytest`. A green ✓ means it passes. A red ✗ means click **Details** and read the log, just like pytest output.
   - While tests were still being written, CI failed with ruff `F401` ("imported but unused"), because the test file imported functions it didn't use yet. Then the new test for invalid percents failed on the bug until the fix landed. That's CI doing its job.
6. **Branch protection.** Go to Settings → Rules → Rulesets → New branch ruleset, target the default branch (`main`), and turn on: **Require a pull request before merging**, **Require status checks to pass** (choose `lint-and-test`; it appears after CI has run once), and **Block force pushes**. From now on `main` only changes through a reviewed PR with green checks.
7. **Review** your own PR in the **Files changed** tab, as a teammate would (at work: 1–2 approvals).
8. **Squash and merge**, delete the branch on GitHub, then sync locally:
   ```bash
   git switch main
   git pull
   git branch -d feat/unit-tests-exercise
   git fetch --prune
   ```
   With a squash merge, `git branch -d` may say the branch is "not fully merged". That's expected, because the commits were squashed into one. Check that the PR shows **Merged**, then use `git branch -D` (capital D).

## What I practised
- `assert` and `AssertionError`
- writing tests with pytest, and running them on a folder, a file, or with `-v`
- `pytest.raises(TypeError)` / `pytest.raises(ValueError)` to test that bad input raises the right error
- testing the happy path **and** edge cases (empty list, 0%, 100%)
- organising tests in a `tests/` package, named `test_*.py`, and what a package and `__init__.py` are
- reading type hints like `def parse_price(text: str) -> float:`
- finding a real bug with a failing test, fixing it, and seeing the test pass
- `pytest.approx` for comparing floats, and running pytest with `-q` and `--version`
- Git: an Issue first, a `feat/` branch, Conventional Commits, a PR template, CI with GitHub Actions (ruff and pytest), branch protection and squash merge
