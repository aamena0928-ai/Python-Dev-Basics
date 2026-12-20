"""Sales report: read a messy sales CSV, clean it, and write a summary (Extract → Transform → Load)."""

import csv
import os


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


def summarize_sales(clean_rows):
    """Return total sales per region as a dict, e.g. {"North": 1263.48, ...}."""
    totals = {}  # running totals: one number per region, not every row (like RETAIN in SAS)
    for row in clean_rows:
        amount = row["quantity"] * row["unit_price"]
        # .get(region, 0): the total so far, or 0 the first time a region appears.
        totals[row["region"]] = totals.get(row["region"], 0) + amount
    # Not rounded here: keep full precision while calculating, round only when presenting.
    return totals


# --- Load ------------------------------------------------------------------
def write_summary(path, totals):
    """Write total sales per region to a CSV, highest total first."""
    # exist_ok=True: no error if output/ is already there (the script can run again and again).
    os.makedirs(os.path.dirname(path), exist_ok=True)
    # Sort the (region, total) pairs by total, biggest first. lambda = a tiny one-line function.
    ranked = sorted(totals.items(), key=lambda item: item[1], reverse=True)
    # "w" = write: creates the file, or OVERWRITES it if it exists.
    with open(path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["region", "total_sales"])
        writer.writeheader()  # first line: region,total_sales
        for region, total in ranked:
            # Round only here, when presenting: full precision was kept during the maths.
            # round() keeps it a number (1162.0), which tools like Power BI read as numeric.
            writer.writerow({"region": region, "total_sales": round(total, 2)})


def write_report(path, totals, rows_read, rows_kept, skipped):
    """Write a plain-text sales report for people to read (counts + totals per region)."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    ranked = sorted(totals.items(), key=lambda item: item[1], reverse=True)
    with open(path, "w", encoding="utf-8") as f:
        # f.write() does not add line breaks itself (unlike print), so every line ends with \n.
        f.write("Sales report\n")
        f.write("============\n")
        f.write(f"Rows read:    {rows_read}\n")
        f.write(f"Rows kept:    {rows_kept}\n")
        f.write(f"Rows skipped: {skipped} (invalid quantity or price)\n\n")
        f.write("Total sales by region\n")
        # One line per region. :<10 = left-align in 10 characters; :>7.2f = right-align in 7,
        # always 2 decimals (text for people, so 1162.00 rather than 1162.0).
        # writelines() writes every line the generator (...for ... in ...) produces: same as a
        # for loop calling f.write() each time, in one step (ruff rule FURB122 prefers it).
        f.writelines(f"{region:<10}{total:>7.2f}\n" for region, total in ranked)
        f.write("-" * 17 + "\n")
        # The grand total is calculated here from the regions, so it can never disagree with them.
        f.write(f"{'Total':<10}{sum(totals.values()):>7.2f}\n")


# --- Run -------------------------------------------------------------------
# Run from inside 11_files_and_csv/: the paths are relative to the terminal's folder.
# Main guard: __name__ is "__main__" only when this file is run directly
# (python sales_report.py). When a test imports it, __name__ is "sales_report", so this
# block is skipped: no files read or written, nothing printed (no import side effects).
if __name__ == "__main__":
    rows = read_sales("data/sales.csv")
    # Unpack the two values clean_sales() returns.
    clean_rows, skipped = clean_sales(rows)
    totals = summarize_sales(clean_rows)
    write_summary("output/summary.csv", totals)
    write_report("output/report.txt", totals, len(rows), len(clean_rows), skipped)
    print(
        f"{len(clean_rows)} rows kept, {skipped} skipped. Wrote summary.csv and report.txt"
    )
