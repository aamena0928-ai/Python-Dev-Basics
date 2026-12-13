"""Sales report: read a messy sales CSV, clean it, and write a summary (Extract → Transform → Load)."""

import csv

# --- Extract ---------------------------------------------------------------
# Run from inside 11_files_and_csv/: the path is relative to the terminal's folder.
# newline="" lets the csv module handle line endings itself (recommended by the Python docs).
with open("data/sales.csv", "r", encoding="utf-8", newline="") as f:
    # DictReader uses the header row as keys, so each row is a dict like
    # {"order_id": "1001", "region": "North", ...}. Every value is a str (no type guessing).
    reader = csv.DictReader(f)
    for row in reader:
        print(row)
