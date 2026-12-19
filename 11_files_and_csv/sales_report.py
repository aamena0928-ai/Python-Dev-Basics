"""Sales report: read a messy sales CSV, clean it, and write a summary (Extract → Transform → Load)."""

import csv


# --- Extract ---------------------------------------------------------------
def read_sales(path):
    """Read a sales CSV and return its data rows as a list of dicts (all values are str)."""
    # newline="" lets the csv module handle line endings itself (recommended by the Python docs).
    with open(path, "r", encoding="utf-8", newline="") as f:
        # DictReader uses the header row as keys, so each row is a dict like
        # {"order_id": "1001", "region": "North", ...}. The header is not returned as a row.
        reader = csv.DictReader(f)
        # list() pulls every row out of the reader while the file is still open.
        # The list stays in memory after the file closes, ready for Transform and Load.
        return list(reader)


# Run from inside 11_files_and_csv/: the path is relative to the terminal's folder.
rows = read_sales("data/sales.csv")
print(len(rows))  # 10: data rows only
