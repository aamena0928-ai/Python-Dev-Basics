"""
Unit tests for sales_cleaning.py, the functions that clean raw sales data
(names, prices, totals and discounts) before it goes into a report.

What the tests cover:
    - normal input: messy names, prices with "$" and ",", lists of prices
    - bad input: the right error is raised (TypeError, ValueError)
    - edge cases: empty text, an empty list, 0% and 100% discounts,
      and percents just outside the 0-100 range
    - floats: pytest.approx, because 0.1 + 0.2 is not exactly 0.3

test_apply_discount_invalid_percent found a real bug: negative percents
were accepted (a "discount" that raised the price). It now guards against
that bug coming back (a regression test).

Run all the tests (from the 10_unit_tests folder):
    uv run pytest tests -v
"""

import pytest

from sales_cleaning import apply_discount, clean_name, parse_price, total_sales


# clean_name: messy spacing and mixed case become a tidy Title Case name,
# and a name that is already clean stays the same.
def test_clean_name():
    assert clean_name("  aLiCe smith ") == "Alice Smith"
    assert clean_name("BOB") == "Bob"
    assert clean_name("Chen Wei") == "Chen Wei"


# clean_name rejects anything that isn't text (e.g. a number from a bad
# column) with a clear TypeError, instead of failing somewhere later.
def test_clean_name_not_text():
    with pytest.raises(TypeError):
        clean_name(42)


# parse_price turns price text into a number: with "$" and ",", a plain
# number, and extra spaces around it, keeping the cents.
def test_parse_price():
    assert parse_price("$20,000.50") == 20000.50
    assert parse_price("7000.67") == 7000.67
    assert parse_price(" 7.67 ") == 7.67


# parse_price rejects an empty cell, a spaces-only cell and text that isn't a
# number. Each bad input has its own pytest.raises block: the first error
# ends a block, so a second line in the same block would never be checked.
def test_parse_price_invalid():
    with pytest.raises(ValueError):
        parse_price("")
    with pytest.raises(ValueError):
        parse_price("   ")
    with pytest.raises(ValueError):
        parse_price("ten")


# total_sales adds up a normal list of prices, and the edge case of an
# empty list (no sales) gives 0, not an error.
def test_total_sales():
    assert total_sales([5.67, 4.67, 1.23]) == 11.57
    assert total_sales([]) == 0


# apply_discount: a normal discount, plus the edge cases 0% (price
# unchanged) and 100% (free).
def test_apply_discount():
    assert apply_discount(100, 20) == 80.00
    assert apply_discount(50, 0) == 50.00
    assert apply_discount(50, 100) == 0.00


# apply_discount rejects percents outside 0-100, just past each limit.
# This test found a bug: -1 was accepted and raised the price instead of
# lowering it. The fix is in sales_cleaning.py, and this test keeps it fixed.
def test_apply_discount_invalid_percent():
    with pytest.raises(ValueError):
        apply_discount(50, 150)
    with pytest.raises(ValueError):
        apply_discount(50, -1)


# Floats: 0.1 + 0.2 is 0.30000000000000004 in binary, so plain sums are
# compared with pytest.approx. total_sales rounds to cents, so its result
# can be compared exactly.
def test_float_prices():
    assert 0.1 + 0.2 == pytest.approx(0.3)
    assert total_sales([0.1, 0.2]) == 0.3
