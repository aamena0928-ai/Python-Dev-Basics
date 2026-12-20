"""
Unit tests for sales_report.py, the Extract -> Transform -> Load pipeline
that turns a messy sales CSV into totals per region.

What the tests cover:
    - clean_sales(): text is tidied, numbers are converted, invalid rows are
      skipped and counted
    - summarize_sales(): totals per region add up correctly
    - the invariant rows read = rows kept + rows skipped (no row lost silently)

Tests use small hand-made rows, not data/sales.csv, so each test shows
exactly which case it checks and never depends on (or changes) real files.

Run all the tests (from the 11_files_and_csv folder):
    pytest tests -v
"""

import pytest

from sales_report import clean_sales, summarize_sales


def test_clean_sales_tidies_text():
    # Arrange: one row shaped like csv.DictReader output (every value is a str).
    # Quantity and price are valid on purpose, so the row is kept and can be checked.
    rows = [
        {
            "region": " south ",
            "product": "  Stapler  ",
            "quantity": "1",
            "unit_price": "7.99",
        }
    ]

    # Act: clean_sales() returns two values. "_" = a value we must unpack but don't
    # need here (Python convention; ruff RUF059 flags an unused name like "skipped").
    clean_rows, _ = clean_sales(rows)

    # Assert: spaces stripped, Title Case applied.
    assert clean_rows[0]["region"] == "South"
    assert clean_rows[0]["product"] == "Stapler"


def test_clean_sales_skips_invalid_rows():
    # Arrange: one valid row and the two kinds of bad value found in data/sales.csv.
    rows = [
        # valid
        {"region": "North", "product": "Pen", "quantity": "2", "unit_price": "1.20"},
        # bad quantity: int("abc") raises ValueError
        {"region": "East", "product": "Pen", "quantity": "abc", "unit_price": "1.20"},
        # empty price: float("") raises ValueError
        {"region": "West", "product": "Pen", "quantity": "1", "unit_price": ""},
    ]

    # Act
    clean_rows, skipped = clean_sales(rows)

    # Assert: only the valid row is kept; the two bad rows are skipped and counted.
    assert len(clean_rows) == 1
    assert skipped == 2
    # Invariant: every row read is either kept or skipped, so none is lost silently.
    assert len(rows) == len(clean_rows) + skipped


def test_summarize_sales_totals_per_region():
    # Arrange: rows already cleaned (numbers, not str), as clean_sales() returns them.
    # 0.10 + 0.20 is the classic float trap: Python gives 0.30000000000000004.
    clean_rows = [
        {"region": "North", "product": "Pen", "quantity": 1, "unit_price": 0.10},
        {"region": "North", "product": "Pen", "quantity": 1, "unit_price": 0.20},
        {"region": "South", "product": "Pen", "quantity": 2, "unit_price": 1.50},
    ]

    # Act
    totals = summarize_sales(clean_rows)

    # Assert: North = 1 x 0.10 + 1 x 0.20 = 0.30; South = 2 x 1.50 = 3.00.
    # pytest.approx = equal within a tiny tolerance. Plain == fails on North
    # (0.30000000000000004 != 0.3). Used on every money total for consistency.
    assert totals["North"] == pytest.approx(0.3)
    assert totals["South"] == pytest.approx(3.0)
