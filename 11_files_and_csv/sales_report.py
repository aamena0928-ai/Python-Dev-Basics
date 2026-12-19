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


# --- Transform -------------------------------------------------------------
def clean_sales(rows):
    """Clean the rows: tidy text, convert numbers, and skip rows whose numbers are invalid.

    Returns (clean_rows, skipped): the good rows and how many rows were skipped.
    """
    clean_rows = []
    skipped = 0
    for row in rows:
        # " south " -> "South", "EAST" -> "East": same spelling, so GROUP BY region works.
        row["region"] = row["region"].strip().title()
        row["product"] = row["product"].strip().title()
        # Numbers arrive as str. Fix what is certain (commas); skip what would need a guess.
        try:
            row["quantity"] = int(row["quantity"])
            # "1,200.00" -> "1200.00": float() doesn't accept thousands separators.
            row["unit_price"] = float(row["unit_price"].replace(",", ""))
        except ValueError:
            # Can't know the true value (e.g. "abc" or empty), so skip the row instead of guessing,
            # and count it so the report can say how many rows were left out.
            skipped += 1
            continue  # jump to the next row: a skipped row is never appended
        clean_rows.append(row)
    return clean_rows, skipped


# --- Run -------------------------------------------------------------------
# Run from inside 11_files_and_csv/: the path is relative to the terminal's folder.
rows = read_sales("data/sales.csv")
clean_rows, skipped = clean_sales(rows)  # unpack the two values clean_sales() returns
print(len(clean_rows), "rows kept,", skipped, "skipped")
