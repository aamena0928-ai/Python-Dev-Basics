# 11 Files and CSV: Sales report

A small ETL pipeline that reads a messy monthly sales export, cleans it, and writes a summary CSV and a plain-text report.

| Step | What happens | Python tools |
|---|---|---|
| **Extract** | Read `data/sales.csv` into a list of dictionaries | `open()`, `csv.DictReader` |
| **Transform** | Tidy text (`" south "` → `"South"`), convert quantity and price to numbers (removing thousands commas), skip and count rows that can't be converted, total sales per region | `str.strip()`, `str.title()`, `int()`, `float()`, `try/except ValueError`, `dict.get()` |
| **Load** | Write `output/summary.csv` (highest total first) and `output/report.txt` | `csv.DictWriter`, `sorted(key=lambda ...)`, `round()`, f-strings |

With the sample data: 10 rows read, 8 kept, 2 skipped (a quantity of `"abc"` and an empty price). Invalid rows are skipped rather than guessed, and counted so the report says how many were left out.

## Project structure

```
11_files_and_csv/
├── README.md
├── requirements.txt
├── data/
│   └── sales.csv            # raw input (small sample data, safe to commit)
├── sales_report.py          # read → clean → write
├── output/                  # created when you run the script (ignored by Git)
└── tests/
    ├── __init__.py
    └── test_sales_report.py
```

## Setup

From inside `11_files_and_csv/`:

```powershell
uv venv
.venv\Scripts\activate
uv pip install -r requirements.txt
```

## Run

```powershell
python sales_report.py
```

## Test and lint

```powershell
pytest tests -v
ruff check .
ruff format --check .
```

## Tests

`tests/test_sales_report.py` uses small hand-made rows (not `data/sales.csv`), so each test shows exactly which case it checks and never reads or overwrites real files:

- `clean_sales()` tidies text
- `clean_sales()` skips and counts invalid rows, and every row read is either kept or skipped (rows read = kept + skipped)
- `summarize_sales()` totals each region, compared with `pytest.approx` because `0.10 + 0.20` is `0.30000000000000004` in floating point

CI (`.github/workflows/ci.yml`) runs ruff and these tests on every pull request.

## What I learned

- File modes: `"r"` read, `"w"` overwrite, `"a"` append; `newline=""` when using the `csv` module
- `with open(...)` closes the file automatically, even if an error happens
- `csv.DictReader` turns each row into a dictionary keyed by the header; `csv.DictWriter` writes dictionaries back out
- Fix what is certain (spaces, case, commas), skip and count what would need a guess
- Keep full precision while calculating; round only when presenting
- Sorting a dictionary's items by value: `sorted(totals.items(), key=lambda item: item[1], reverse=True)`
- `if __name__ == "__main__":` keeps the pipeline from running when tests import the module (no import side effects)
- Unit tests on hand-made data, invariants as tests, and `pytest.approx` for floats
