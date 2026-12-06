"""
Unit tests for sales_cleaning.py.

Topics covered:
    - assert: check that something is True. If it's False, Python raises
      an AssertionError and pytest marks the test as FAILED.
    - pytest finds tests by name: files must start with test_ and so must
      the test functions inside them.
    - pytest.raises(SomeError): check that code raises the right error.
    - a tests/ folder with __init__.py, kept separate from the code.
    - one small test per behaviour, with a name that says what it checks.
    - pytest.approx: compare floats safely (bonus TODO 8).

Run all the tests (from the 10_unit_tests folder):
    uv run pytest tests

How to work through it:
    The first test is written for you as an example. Then solve the TODOs
    in order and run pytest after each one.

    Careful: a test with only `pass` in it PASSES, because nothing failed.
    An empty test proves nothing, so replace every `pass` with asserts.
"""

import pytest

from sales_cleaning import apply_discount, clean_name, parse_price, total_sales


# -----------------------------------------------------------------------------
# Worked example: test the normal ("happy path") behaviour of clean_name
# -----------------------------------------------------------------------------
# Each assert checks one input -> expected output. Test a few different
# kinds of input: messy spacing, mixed case, already clean.
def test_clean_name():
    assert clean_name("  aLiCe smith ") == "Alice Smith"
    assert clean_name("BOB") == "Bob"
    assert clean_name("Chen Wei") == "Chen Wei"


# -----------------------------------------------------------------------------
# TODO 1: test that clean_name raises TypeError when given a number
# -----------------------------------------------------------------------------
# Use pytest.raises in a `with` block. The test PASSES only if the code
# inside the block raises that exact kind of error.
#
# One example (different data):
#     with pytest.raises(TypeError):
#         len(42)
def test_clean_name_not_text():
    with pytest.raises(TypeError):
        clean_name(42)


# -----------------------------------------------------------------------------
# TODO 2: test parse_price with good input
# -----------------------------------------------------------------------------
# Write 3 asserts: a price with "$" and ",", a plain number, and one with
# spaces around it.
#
# One example (different data):
#     assert int(" 7 ") == 7
def test_parse_price():
    assert parse_price("$20,000.50") == 20000.50
    assert parse_price("7000.67") == 7000.67
    assert parse_price(" 7.67 ") == 7.67


# -----------------------------------------------------------------------------
# TODO 3: test that parse_price raises ValueError for bad input
# -----------------------------------------------------------------------------
# Check two bad inputs: an empty string "" and text that isn't a number.
# Use a separate `with pytest.raises(...)` block for each one. Inside one
# block, the first error ends the block, so a second line would never run.
#
# One example (different data):
#     with pytest.raises(ValueError):
#         int("ten")
def test_parse_price_invalid():
    with pytest.raises(ValueError):
        parse_price("   ")
    with pytest.raises(ValueError):
        parse_price("ten")


# -----------------------------------------------------------------------------
# TODO 4: test total_sales
# -----------------------------------------------------------------------------
# Test a normal list, and an edge case: an empty list [].
# Edge cases (empty, zero, very large, missing) are where bugs usually hide,
# so teams always test them.
#
# One example (different data):
#     assert max([3, 9, 4]) == 9
def test_total_sales():
    assert total_sales([5.67, 4.67, 1.23]) == 11.57
    assert total_sales([]) == 0


# -----------------------------------------------------------------------------
# TODO 5: test apply_discount with valid percents
# -----------------------------------------------------------------------------
# Test a normal discount (e.g. 20% off 100), and the edge cases 0% and 100%.
#
# One example (different data):
#     assert round(10 / 3, 2) == 3.33
def test_apply_discount():
    assert apply_discount(100, 20) == 80.00
    assert apply_discount(50, 0) == 50.00
    assert apply_discount(50, 100) == 0.00


# -----------------------------------------------------------------------------
# TODO 6: test that apply_discount rejects invalid percents
# -----------------------------------------------------------------------------
# A percent must be between 0 and 100. Test one value ABOVE 100 and one
# value BELOW 0, each in its own pytest.raises(ValueError) block.
#
# One of these checks will FAIL. That's the bug! Read pytest's output: it
# says "DID NOT RAISE" and shows the line. Then go to TODO 7.
#
# One example (different data):
#     with pytest.raises(ValueError):
#         float("not a number")
def test_apply_discount_invalid_percent():
    with pytest.raises(ValueError):
        apply_discount(50, 150)
    with pytest.raises(ValueError):
        apply_discount(50, -1)


# -----------------------------------------------------------------------------
# TODO 7: fix the bug in sales_cleaning.py
# -----------------------------------------------------------------------------
# Open sales_cleaning.py and fix apply_discount so it raises ValueError for
# BOTH cases from TODO 6. Then run pytest again: everything should pass.
# This is the real reason teams write tests: they catch bugs before users do.
#
# One example (different data):
#     if age < 0 or age > 120:
#         raise ValueError("age must be between 0 and 120.")


# -----------------------------------------------------------------------------
# TODO 8 (bonus, from the pytest docs): compare floats with pytest.approx
# -----------------------------------------------------------------------------
# Computers store decimals like 0.1 slightly inaccurately, so
# 0.1 + 0.2 == 0.3 is False! (Try it: uv run python -c "print(0.1 + 0.2)")
# That's why total_sales rounds its result. In tests, pytest.approx(x)
# means "equal to x, give or take a tiny rounding error".
#
# Write 2 asserts:
#   1. that the plain sum 0.1 + 0.2 equals pytest.approx(0.3)
#   2. that total_sales([0.1, 0.2]) == 0.3 (no approx needed, because
#      total_sales rounds)
#
# One example (different data):
#     assert 1.1 * 3 == pytest.approx(3.3)
def test_float_prices():
    assert 0.1 + 0.2 == pytest.approx(0.3)
    assert total_sales([0.1, 0.2]) == 0.3
