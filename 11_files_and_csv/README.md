# 11 Files and CSV: Sales report

A small ETL pipeline that reads a messy monthly sales export, cleans it, and writes a summary CSV and a plain-text report.

| Step | What happens | Python tools |
|---|---|---|
| **Extract** | Read `data/sales.csv` into a list of dictionaries | `open()`, `csv.DictReader` |
| **Transform** | Strip spaces, convert prices to numbers, skip bad rows, sort | `str.strip()`, `float()`, `try/except`, `sorted(key=lambda ...)` |
| **Load** | Write `output/summary.csv` and `output/report.txt` | `csv.DictWriter`, `open(..., "w")` |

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

## What I learned

- File modes: `"r"` read, `"w"` overwrite, `"a"` append
- `with open(...)` closes the file automatically, even if an error happens
- `csv.DictReader` turns each row into a dictionary keyed by the header
- `csv.DictWriter` writes dictionaries back out as CSV rows
- Sorting a list of dictionaries with `sorted(rows, key=lambda row: row["amount"])`